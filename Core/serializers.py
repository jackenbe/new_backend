from rest_framework import serializers
from .models import Report
from django.contrib.auth.models import User


class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ['longitude', 'latitude', 'media', 'description']


class ReportGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ['name', 'longitude', 'latitude', 'media', 'description', 'huntable', 'invasive']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        field=['username', 'password']

    def create(self, validated_data):
        user = User(
            username = validated_data['username']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
