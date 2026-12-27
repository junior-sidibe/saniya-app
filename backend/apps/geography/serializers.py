from rest_framework import serializers
from .models import Commune, Quartier


class CommuneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Commune
        fields = ['id', 'name']


class QuartierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quartier
        fields = ['id', 'name', 'commune']