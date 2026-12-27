from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions

from .models import Commune, Quartier
from .serializers import CommuneSerializer, QuartierSerializer


class CommuneListView(generics.ListAPIView):
    queryset = Commune.objects.order_by('name')
    serializer_class = CommuneSerializer
    permission_classes = [permissions.AllowAny]


class QuartierListView(generics.ListAPIView):
    serializer_class = QuartierSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Quartier.objects.order_by('name')
        commune = self.request.query_params.get('commune', '')
        if commune.isdigit():
            queryset = queryset.filter(commune_id=commune)
        return queryset
