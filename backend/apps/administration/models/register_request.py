from django.db import models
from django.db.models import Q

class RegisterRequest(models.Model):
    class Status(models.TextChoices):
        PENDING= "pending"
        APPROVED= "approved"
        REJECTED= "rejected"
        
    username = models.CharField(max_length=150)
    password_hash = models.CharField(max_length=128)
    message = models.CharField(max_length=300, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-created"]
        constraints = [
            models.UniqueConstraint(
                fields=["username"],
                condition=Q(status="pending"),
                name="one_pending_request_per_username",
            ),
        ]
    
    def __str__(self):
        return f"{self.username} ({self.status})"