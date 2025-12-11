# pets/serializers.py
from rest_framework import serializers
from .models import Pet


class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = [
            'id',
            'name',
            'species',
            'breed',
            'gender',
            'date_of_birth',
            'notes',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        # Owner will be set from the authenticated user
        user = self.context['request'].user
        return Pet.objects.create(owner=user, **validated_data)