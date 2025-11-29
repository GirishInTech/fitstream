from rest_framework import serializers
from .models import FitnessRecord

class FitnessRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = FitnessRecord
        fields = ['id', 'user', 'data_type', 'value', 'timestamp', 'source', 'created_at']
        read_only_fields = ['id', 'created_at']

