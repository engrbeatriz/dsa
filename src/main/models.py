from django.db import models
from users.models import Organization

class Event(models.Model):
    title = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()
    description = models.TextField()

    posted_by = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="events"
    )

    def __str__(self):
        return f"{self.title} - {self.posted_by.name}"

