from rest_framework import serializers
from .models import Entry, Skill, Tag, SkillTag

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'

class SkillSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    class Meta:
        model = Skill
        fields = '__all__'

class SkillTagSerializer(serializers.ModelSerializer):
    skill = SkillSerializer()
    class Meta:
        model = SkillTag
        fields = '__all__'

class EntrySerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)
    class Meta:
        model = Entry
        fields = ['id', 'user', 'title', 'description', 'created_at', 'skills']
