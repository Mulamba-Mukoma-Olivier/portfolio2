from django import forms
from .models import Skill

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'icon', 'level', 'category', 'description', 'experience_years', 'projects_count', 'key_features', 'use_cases', 'certifications', 'related_skills']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la compétence'}),
            'icon': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'fab fa-python'}),
            'level': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '85', 'min': 0, 'max': 100}),
            'category': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Framework, Langage de Programmation, etc.'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Description de la compétence'}),
            'experience_years': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '3 ans'}),
            'projects_count': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '10+ projets'}),
            'key_features': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Feature 1", "Feature 2"]'}),
            'use_cases': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Use case 1", "Use case 2"]'}),
            'certifications': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Certification 1", "Certification 2"]'}),
            'related_skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Skill 1", "Skill 2"]'}),
        }
