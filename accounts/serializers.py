# accounts/serializers.py
from django.contrib.auth.models import User
from rest_framework import serializers


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
<<<<<<< HEAD
        user.set_password(password)  # hash the password
=======
        user.set_password(password)  # hashes password
>>>>>>> b81eb5c50b593d6948c5e8aea29f2d65d6811bf6
        user.save()
        return user
