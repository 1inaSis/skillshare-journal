from django import forms
from .models import Entry, Skill, Tag

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['title', 'content', 'skills', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Entry Title'}),
            'content': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Write your entry...'}),
            'skills': forms.SelectMultiple(attrs={'class': 'form-multiselect'}),
            'tags': forms.SelectMultiple(attrs={'class': 'form-multiselect'}),
        }
