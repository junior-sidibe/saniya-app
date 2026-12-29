from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions, serializers

from .models import WasteReception


class ReceptionSerializer(serializers.ModelSerializer):
    quantity_kg = serializers.DecimalField(max_digits=10, decimal_places=2,
                                           min_value=0.01)

    class Meta:
        model = WasteReception
        fields = ['id', 'waste_type', 'collection', 'quantity_kg',
                  'treatment', 'received_at']


class IsCenterAgent(permissions.BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return (user.is_authenticated and user.treatment_center_id is not None
                and user.roles.filter(name='AGENT_CENTRE').exists())


class ReceptionListCreateView(generics.ListCreateAPIView):
    serializer_class = ReceptionSerializer
    permission_classes = [IsCenterAgent]

    def get_queryset(self):
        return WasteReception.objects.filter(
            center=self.request.user.treatment_center).order_by('-received_at')

    def perform_create(self, serializer):
        serializer.save(center=self.request.user.treatment_center)