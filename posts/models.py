from django.db import models
# Create your models here.
from django.db import models
from django.utils import timezone


class Task(models.Model):
    title = models.CharField(max_length=200)

    completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    completed_at = models.DateTimeField(null=True, blank=True)

    def complete_task(self):
        self.completed = True
        self.completed_at = timezone.now()
        self.save()

    def execution_time(self):
        if self.completed_at:
            return self.completed_at - self.created_at
        return None

    def __str__(self):
        return self.title