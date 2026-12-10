from rest_framework import serializers

from apps.notes.models.answers import Answer

class AnswerSerializer(serializers.ModelSerializer):
    clear_image = serializers.BooleanField(write_only=True, required=False)

    class Meta:
        model = Answer
        fields = ["title", "description", "image", "clear_image"]
        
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
        data["image"] = f"/api/notes/{instance.note_id}/answer/image/" if instance.image else None
        return data