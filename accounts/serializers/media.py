from rest_framework import serializers


class ProfileImageSerializer(serializers.Serializer):
    image = serializers.ImageField()


class UserFileSerializer(serializers.Serializer):
    file = serializers.FileField()