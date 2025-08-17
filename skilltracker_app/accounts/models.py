from django.contrib.auth.models import AbstractUser
from django.db import models


class UserProfile(AbstractUser):
    # skill level choices
    SKILL_LEVELS = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]
    
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    skill_level = models.CharField(max_length=20, choices=SKILL_LEVELS, default='beginner')
    bio = models.TextField(max_length=500, blank=True)
    date_joined = models.DateTimeField(auto_now_add=True)  # when user joined
    
    def __str__(self):
        return self.username
