from rest_framework import serializers

from .models import Report


class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ['id', 'description', 'photo', 'latitude', 'longitude',
                  'waste_type', 'quartier', 'status', 'created_at']
        read_only_fields = ['status']
        extra_kwargs = {
            'latitude': {'min_value': -90, 'max_value': 90},
            'longitude': {'min_value': -180, 'max_value': 180},
        }
class ManagerReportSerializer(serializers.ModelSerializer):
        class Meta:
         model = Report
         fields = ['id', 'description', 'photo', 'latitude', 'longitude',
                  'waste_type', 'quartier', 'status', 'rejection_reason',
                  'created_at']
         read_only_fields = fields