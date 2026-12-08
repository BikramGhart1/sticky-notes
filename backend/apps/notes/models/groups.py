from django.db import models
from django.core.validators import RegexValidator
from django.conf import settings

hex_color = RegexValidator(r"^#[0-9a-fA-F]{6}$", "Use a color like #FFE08A")

class Group(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="note_groups")
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    color = models.CharField(max_length=7, default="#8AB4F8", validators=[hex_color])
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["owner", "title"], name="unique_group_title_per_owner"),
        ]
    
    def __str__(self):
        return self.title