from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'image', 'technologies', 'features', 'github_url', 'demo_url', 'status', 'full_description', 'challenges', 'learnings']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre du projet'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description courte du projet'}),
            'image': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'URL de l\'image'}),
            'technologies': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Python", "Django", "React"]'}),
            'features': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Feature 1", "Feature 2"]'}),
            'github_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://github.com/...'}),
            'demo_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://demo.com'}),
            'status': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'En cours / Terminé'}),
            'full_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Description complète du projet'}),
            'challenges': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Défi 1", "Défi 2"]'}),
            'learnings': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '["Apprentissage 1", "Apprentissage 2"]'}),
        }
