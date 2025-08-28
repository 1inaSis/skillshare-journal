from django.db import models
from users.models import User

class Tag(models.Model):
    name = models.CharField(max_length=50)

class Skill(models.Model):
    name = models.CharField(max_length=50)
    tags = models.ManyToManyField(Tag, related_name='skills')

class Entry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='entries')
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    skills = models.ManyToManyField(Skill, through='SkillTag')

class SkillTag(models.Model):
    entry = models.ForeignKey(Entry, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    level = models.IntegerField(default=1)  # 1-5

