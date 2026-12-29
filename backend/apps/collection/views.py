from django.shortcuts import render

# Create your views here.
from rest_framework import generics

from apps.reports.permissions import IsManager
from .models import Collection
from .serializers import CollectionSerializer

from django.db import transaction
from django.utils import timezone
from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.notifications.models import Notification
from apps.reports.models import Report
from .models import Intervention
from .serializers import InterventionSerializer


class CollectionListCreateView(generics.ListCreateAPIView):
    serializer_class = CollectionSerializer
    permission_classes = [IsManager]

    def get_queryset(self):
        return Collection.objects.filter(
            company=self.request.user.company).order_by('-scheduled_at')

    def perform_create(self, serializer):
        serializer.save(company=self.request.user.company)



class IsAgent(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and hasattr(request.user, 'agent')


class MissionListView(generics.ListAPIView):
    serializer_class = InterventionSerializer
    permission_classes = [IsAgent]

    def get_queryset(self):
        return Intervention.objects.filter(
            collection__agents=self.request.user.agent).order_by('-id')


class InterventionActionView(APIView):
    action = None

    def get_permissions(self):
        return [IsAgent() if self.action in ('start', 'finish') else IsManager()]

    @transaction.atomic
    def post(self, request, pk):
        if self.action in ('start', 'finish'):
            queryset = Intervention.objects.filter(collection__agents=request.user.agent)
        else:
            queryset = Intervention.objects.filter(collection__company=request.user.company)
        item = generics.get_object_or_404(queryset, pk=pk)

        S = Intervention.Status
        expected = {'start': S.PLANNED, 'finish': S.IN_PROGRESS,
                    'validate': S.TO_VALIDATE, 'refuse': S.TO_VALIDATE}
        if item.status != expected[self.action]:
            return Response({'detail': 'Action impossible à ce stade.'}, status=400)

        report, collection = item.report, item.collection
        if self.action == 'start':
            item.status, item.started_at = S.IN_PROGRESS, timezone.now()
            report.status = Report.Status.IN_PROGRESS
            collection.status = collection.Status.IN_PROGRESS
        elif self.action == 'finish':
            item.status, item.finished_at = S.TO_VALIDATE, timezone.now()
            item.observation = str(request.data.get('observation', ''))
        elif self.action == 'refuse':
            item.status = S.REFUSED
            Intervention.objects.create(collection=collection, report=report)
        else:
            item.status, item.validated_at = S.VALIDATED, timezone.now()
            item.validator = request.user
            report.status = Report.Status.RESOLVED
            Notification.objects.create(
                user=report.author,
                message=f'Votre signalement n° {report.pk} est résolu.')

        item.save()
        report.save()
        if self.action == 'validate' and not collection.interventions.exclude(
                report__status=Report.Status.RESOLVED).exists():
            collection.status = collection.Status.DONE
        collection.save()
        return Response(InterventionSerializer(item).data)

