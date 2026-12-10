from rest_framework import serializers

from apps.notes.models.notes import Note
from apps.notes.serializers.answers_serializer import AnswerSerializer

class NoteSerializer(serializers.ModelSerializer):
    answer = AnswerSerializer(read_only=True, allow_null=True)
    clear_image = serializers.BooleanField(write_only=True, required=False)

    class Meta:
        model = Note
        fields = [
            "id", "title", "description", "image", 
            "priority", "is_starred", "color", "group",
            "x", "y", "w", "h", "z",
            "created", "updated", "answer", "clear_image"
        ]
        read_only_fields = ["created", "updated"]
        extra_kwargs = {
            "x": {"min_value": 0, "max_value": 5000},
            "y": {"min_value": 0, "max_value": 100000},
            "w": {"min_value": 80, "max_value": 1200},
            "h": {"min_value": 60, "max_value": 2000},
            "z": {"min_value": 0},
        }
        
    def validate_group(self, group):
        if group is not None and group.owner != self.context["request"].user:
            raise serializers.ValidationError("Group not found.")
        return group

    def validate(self, attrs):
        def current(name):
            if name in attrs:
                return attrs[name]
            return getattr(self.instance, name, "") if self.instance else ""

        image = current("image")
        if attrs.get("clear_image") and "image" not in attrs:
            image = None

        has_title = bool((current("title") or "").strip())
        has_description = bool((current("description") or "").strip())
        if not (has_title or has_description or image):
            raise serializers.ValidationError("Add a title, a description or an image.")
        return attrs

    def create(self, validated_data):
        validated_data.pop("clear_image", None)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if validated_data.pop("clear_image", False) and "image" not in validated_data:
            validated_data["image"] = None
        return super().update(instance, validated_data)

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["image"] = f"/api/notes/{instance.pk}/image/" if instance.image else None
        return data