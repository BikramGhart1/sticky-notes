from rest_framework import serializers
from apps.notes.models.groups import Group

class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ["id", "title", "description", "color"]

    def validate_title(self, value):
        value = value.strip()
        taken = Group.objects.filter(owner=self.context["request"].user, title=value)
        if self.instance:
            taken = taken.exclude(pk=self.instance.pk)
        if taken.exists():
            raise serializers.ValidationError("You already have a group with this name.")
        return value