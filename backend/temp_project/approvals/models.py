from django.db import models
from django.contrib.auth.models import User

from records.models import EmissionRecord


class ApprovalLog(models.Model):

    ACTION_CHOICES = [
        ('APPROVED', 'APPROVED'),
        ('REJECTED', 'REJECTED'),
    ]

    emission_record = models.ForeignKey(
        EmissionRecord,
        on_delete=models.CASCADE
    )

    reviewed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES
    )

    comments = models.TextField(
        blank=True,
        null=True
    )

    reviewed_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.emission_record.id} - {self.action}"