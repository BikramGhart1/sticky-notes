from django.db import models
from django.db.models import Q
from apps.notes.models.groups import Group
from django.core.validators import RegexValidator
from django.conf import settings

hex_color = RegexValidator(r"^#[0-9a-fA-F]{6}$", "Use a color like #FFE08A")

# "has at least a title, a description or an image"
HAS_CONTENT = Q(title__gt="") | Q(description__gt="") | ~Q(image="")

class Note(models.Model):
    class Priority(models.IntegerChoices):
        NONE = 0
        LOW = 1
        MEDIUM = 2
        HIGH = 3
        
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notes")
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True, related_name="notes")

    title = models.CharField(max_length=200, blank=True)
    description = models.CharField(blank=True)
    image = models.ImageField(upload_to="notes/", blank=True)

    priority = models.IntegerField(choices=Priority.choices, default=Priority.NONE)
    is_starred = models.BooleanField(default=False)
    color = models.CharField(max_length=7, blank=True, validators=[hex_color])

    x = models.FloatField(default=20)
    y = models.FloatField(default=20)
    w = models.FloatField(default=240)
    h = models.FloatField(default=160)
    z = models.FloatField(default=0)

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["z", "id"]
        constraints = [
            models.CheckConstraint(condition=HAS_CONTENT, name="note_has_content"),
        ]