from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    priority = models.IntegerField(default=0)
    
    def __str__(self):
        return self.title
