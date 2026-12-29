from django.db.models import Count
from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.collection.models import Collection
from apps.reports.models import Report


class DashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        roles = set(user.roles.values_list('name', flat=True))
        reports = Report.objects.all()
        collections = Collection.objects.all()

        if not (user.is_superuser or 'ADMINISTRATEUR' in roles):
            if 'MUNICIPAL' not in roles or not user.supervised_commune_id:
                return Response({'detail': 'Accès refusé.'}, status=403)
            commune = user.supervised_commune
            reports = reports.filter(quartier__commune=commune)
            collections = collections.filter(
                interventions__report__quartier__commune=commune).distinct()

        def group(field):
            return list(reports.values(field).annotate(total=Count('id')))

        return Response({
            'reports': reports.count(),
            'by_status': group('status'),
            'by_waste_type': group('waste_type__name'),
            'by_commune': group('quartier__commune__name'),
            'collections_done': collections.filter(
                status=Collection.Status.DONE).count(),
        })