from django.db import models
from django.conf import settings

# Create your models here.


class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    class_name = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username