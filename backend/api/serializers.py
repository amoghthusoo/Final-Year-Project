from rest_framework import serializers

class GenerateRegistrationOtpSerializer(serializers.Serializer):

    email = serializers.EmailField()

class RegistrationSerializer(serializers.Serializer):

    username = serializers.CharField(max_length = 256)
    password = serializers.CharField(max_length = 64)
    email = serializers.EmailField()
    otp = serializers.CharField(max_length = 6)

class LoginSerializer(serializers.Serializer):

    username = serializers.CharField(max_length = 256)
    password = serializers.CharField(max_length = 64)