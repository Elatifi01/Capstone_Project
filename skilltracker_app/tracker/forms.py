from django import forms
from .models import Skill

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'description', 'category', 'difficulty_level']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter skill name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe this skill...'}),
            'category': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Programming, Language, Design'}),
            'difficulty_level': forms.Select(attrs={'class': 'form-control'}),
        }
