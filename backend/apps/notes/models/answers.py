from django.db import models
from django.db.models import Q

from apps.notes.models.notes import Note

# "has at least a title, a description or an image"
HAS_CONTENT = Q(title__gt="") | Q(description__gt="") | ~Q(image="")

class Answer(models.Model):
    note = models.OneToOneField(Note, on_delete=models.CASCADE, related_name="answer")
    title = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="notes/", blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=HAS_CONTENT, name="answer_has_content"),
        ]