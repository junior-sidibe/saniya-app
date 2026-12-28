from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions
from .models import Report
from .serializers import ReportSerializer
from rest_framework.response import Response
from rest_framework.views import APIView

from .permissions import IsManager
from .serializers import ManagerReportSerializer


class ReportListCreateView(generics.ListCreateAPIView):
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Report.objects.filter(author=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)  # RG04


class ReportDetailView(generics.RetrieveAPIView):
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Report.objects.filter(author=self.request.user)


def company_reports(user):
    return Report.objects.filter(quartier__commune__company=user.company)


class ManagerReportListView(generics.ListAPIView):
    serializer_class = ManagerReportSerializer
    permission_classes = [IsManager]

    def get_queryset(self):
        return company_reports(self.request.user).order_by('-created_at')


class ReportDecisionView(APIView):
    permission_classes = [IsManager]
    decision = None

    def post(self, request, pk):
        report = generics.get_object_or_404(company_reports(request.user), pk=pk)
        if report.status != Report.Status.PENDING:
            return Response({'detail': 'Signalement déjà traité.'}, status=400)
        if self.decision == Report.Status.REJECTED:
            reason = str(request.data.get('reason', '')).strip()
            if not reason:
                return Response({'reason': 'Le motif est obligatoire.'}, status=400)
            report.rejection_reason = reason
        report.status = self.decision
        report.save()
        return Response(ManagerReportSerializer(report).data)