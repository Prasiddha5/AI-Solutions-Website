from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone_number', 'company_name', 'country', 'job_title', 'job_details']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter your email address'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your phone number'}),
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your company name'}),
            'country': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Country'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your job title'}),
            'job_details': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Describe your job details', 'rows': 4}),
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'phone_number': 'Phone Number',
            'company_name': 'Company Name',
            'country': 'Country',
            'job_title': 'Job Title',
            'job_details': 'Job Details',
        }




