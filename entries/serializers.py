from rest_framework import serializers
from .models import Entry, Skill, Tag, SkillTag

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class SkillSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Skill
        fields = ['id', 'name', 'tags']

class SkillTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillTag
        fields = ['id', 'skill', 'tag']

class EntrySerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = Entry
        fields = ['id', 'title', 'content', 'skills', 'created_at']
