from django import forms
from .models import CV, Experience, Education, Certification, Language, Contact

class CVForm(forms.ModelForm):
    class Meta:
        model = CV
        fields = ['name', 'title', 'email', 'phone', 'location', 'summary', 'profile_image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom complet'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre professionnel'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+33 6 12 34 56 78'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Paris, France'}),
            'summary': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Résumé professionnel...'}),
            'profile_image': forms.FileInput(attrs={'class': 'form-control'}),
        }

class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = ['position', 'company', 'period', 'description']
        widgets = {
            'position': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Poste occupé'}),
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'entreprise'}),
            'period': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2020 - 2023'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Description de vos responsabilités...'}),
        }

class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = ['degree', 'school', 'year']
        widgets = {
            'degree': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Diplôme obtenu'}),
            'school': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Établissement'}),
            'year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2020'}),
        }

class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        fields = ['name', 'issuer', 'year']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la certification'}),
            'issuer': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Organisme certificateur'}),
            'year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2023'}),
        }

class LanguageForm(forms.ModelForm):
    class Meta:
        model = Language
        fields = ['name', 'level']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de la langue'}),
            'level': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Niveau (ex: Courant, Natif)'}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre nom',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'votre@email.com',
                'required': True
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Sujet du message',
                'required': True
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Votre message...',
                'required': True
            }),
        }
        labels = {
            'name': 'Nom',
            'email': 'Email',
            'subject': 'Sujet',
            'message': 'Message',
        }
