from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import  MessagePost

# Signup Form


# Post form for JLPT messages
class PostForm(forms.ModelForm):
    class Meta:
        model = MessagePost
        fields = ['category', 'title', 'message']


# Contact form
class ContactForm(forms.ModelForm):
    class Meta:
        model = MessagePost
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your message', 'rows': 5}),
        }
