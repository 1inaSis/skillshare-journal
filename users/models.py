from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # Inherits username, email, password, first_name, last_name, etc.
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.username  # optional, makes debugging easier
