from rest_framework import serializers #frontend and backend vache data transfer
from .models import User #user model import kare


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User

        fields = (
            "username",
            "email",
            "password",
            "role",
            "phone",
        )

        extra_kwargs = {
            "email": {"required": True},
        }

    def validate_email(self, value):

        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value

    def validate_phone(self, value):

        if User.objects.filter(phone=value).exists():
            raise serializers.ValidationError(
                "Phone number already exists."
            )

        return value

    def create(self, validated_data):

        user = User.objects.create_user(**validated_data)

        return user