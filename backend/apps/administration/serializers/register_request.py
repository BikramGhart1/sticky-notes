from django.db import IntegrityError
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from apps.administration.models.register_request import RegisterRequest

User = get_user_model()

MAX_PENDING = 20
    
class RegisterRequestCreateRequest(serializers.Serializer):
    username = serializers.RegexField(
        r"^[A-Za-z0-9_]{3,30}$",
        error_messages={"invalid": "Use 3 to 30 letters, numbers or underscores."},
    )
    password = serializers.CharField(write_only=True, trim_whitespace=False, max_length=128)
    message = serializers.CharField(required=False, allow_blank=True, max_length=300)
    website = serializers.CharField(required=False, allow_blank=True, write_only=True)

    def validate_username(self, value):
        value = value.lower()
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("That username is not available.")
        if RegisterRequest.objects.filter(username=value, status=RegisterRequest.Status.PENDING).exists():
            raise serializers.ValidationError("A request for the username is already waiting.")
        return value
    
    def validate(self, attrs):
        if RegisterRequest.objects.filter(status=RegisterRequest.Status.PENDING).count() > MAX_PENDING:
            raise serializers.ValidationError("Registration is busy right now. Please try again later.")
        validate_password(attrs["password"], user=User(username=attrs["username"]))
        return attrs
    
    def create(self, validated_data):
        try:
            return  RegisterRequest.objects.create(
                username=validated_data["username"],
                message=validated_data.get("message", ""),
                password_hash=make_password(validated_data["password"])
            )
        except IntegrityError:
            raise serializers.ValidationError({"username":"A request for that username is already waiting."})

class RegisterRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegisterRequest
        fields = ["username", "message", "status", "created"]
        read_only_fields = fields    