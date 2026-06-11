from django import forms
from .models import ContactLead

class ContactForm(forms.ModelForm):
    """
    Form that allows users to send business inquiries.
    """
    class Meta:
        model = ContactLead
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your Full Name...',
                'class': 'form-input'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Your Email Address...',
                'class': 'form-input'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Your Phone Number (optional)...',
                'class': 'form-input'
            }),
            'subject': forms.TextInput(attrs={
                'placeholder': 'Inquiry Subject...',
                'class': 'form-input'
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Tell us about your project requirements...',
                'class': 'form-textarea',
                'rows': 5
            })
        }
