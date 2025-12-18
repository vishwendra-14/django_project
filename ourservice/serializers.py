from rest_framework import serializers
from .models import Guard

class GuardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guard
        fields = "__all__"
