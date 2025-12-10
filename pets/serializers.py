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
<<<<<<< HEAD
        # owner = current authenticated user
=======
        # owner will be current user (request.user), not from JSON
>>>>>>> b81eb5c50b593d6948c5e8aea29f2d65d6811bf6
        user = self.context['request'].user
        return Pet.objects.create(owner=user, **validated_data)
