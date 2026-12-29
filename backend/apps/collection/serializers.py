from django.db import transaction
from rest_framework import serializers

from apps.companies.models import Agent, Vehicle
from apps.notifications.models import Notification
from apps.reports.models import Report
from .models import Assignment, Collection, Intervention


def ids(queryset):
    return serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, queryset=queryset, allow_empty=False)


class CollectionSerializer(serializers.ModelSerializer):
    report_ids = ids(Report.objects.all())
    agent_ids = ids(Agent.objects.all())      # au moins un agent (RG14)
    vehicle_ids = ids(Vehicle.objects.all())

    class Meta:
        model = Collection
        fields = ['id', 'scheduled_at', 'status', 'observation',
                  'report_ids', 'agent_ids', 'vehicle_ids']
        read_only_fields = ['status']

    def validate(self, data):
        company = self.context['request'].user.company
        day = data['scheduled_at'].date()
        for report in data['report_ids']:
            if (report.quartier.commune.company != company
                    or report.status != Report.Status.VALIDATED):
                raise serializers.ValidationError(f'Signalement {report.pk} non disponible.')
        for agent in data['agent_ids']:
            if agent.company != company or not agent.is_available:
                raise serializers.ValidationError(f'Agent {agent.pk} non disponible.')
        for vehicle in data['vehicle_ids']:
            busy = Collection.objects.filter(
                vehicles=vehicle, scheduled_at__date=day,
                status__in=[Collection.Status.PLANNED, Collection.Status.IN_PROGRESS])
            if (vehicle.company != company or busy.exists()
                    or vehicle.status != Vehicle.Status.AVAILABLE):
                raise serializers.ValidationError(f'Véhicule {vehicle.pk} non disponible.')
        return data

    @transaction.atomic
    def create(self, data):
        reports = dict.fromkeys(data.pop('report_ids'))
        agents = dict.fromkeys(data.pop('agent_ids'))
        vehicles = data.pop('vehicle_ids')
        collection = Collection.objects.create(**data)
        collection.vehicles.set(vehicles)
        for agent in agents:
            Assignment.objects.create(collection=collection, agent=agent)
            Notification.objects.create(user=agent.user,
                                        message=f'Nouvelle mission n° {collection.pk}.')
        for report in reports:
            Intervention.objects.create(collection=collection, report=report)
            report.status = Report.Status.ASSIGNED
            report.save()
            Notification.objects.create(
                user=report.author,
                message=f'Votre signalement n° {report.pk} est affecté.')
        return collection

class InterventionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Intervention
        fields = ['id', 'collection', 'report', 'status', 'observation',
                  'started_at', 'finished_at', 'validated_at']