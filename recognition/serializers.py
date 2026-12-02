from rest_framework import serializers
from .models import Auto

class AutoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Auto
        fields = ["photo", "numbers"]
        extra_kwargs = {"photo": {"write_only": True}}
        read_only_fields = ["numbers"]


