from django.db import models
class Task(models.Model):
    title = models.CharField(max_length=50, default="название нет")
    description = models.TextField(blank=True, default="описание нет")
   
# Create your models here.
