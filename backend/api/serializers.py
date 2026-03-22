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

class GenerateResetPasswordOtpSerializer(serializers.Serializer):

    username = serializers.CharField(max_length = 256)
    email = serializers.CharField(max_length = 256)

class ResetPasswordSerializer(serializers.Serializer):

    username = serializers.CharField(max_length = 256)
    email = serializers.EmailField()
    otp = serializers.CharField(max_length = 6)
    new_password = serializers.CharField(max_length = 64)

class FetchNewsSerializer(serializers.Serializer):
    category = serializers.CharField(max_length = 256)
    news_count = serializers.IntegerField(min_value = 1, max_value = 5)