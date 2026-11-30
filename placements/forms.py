from django import forms
from .models import AttachmentApplication


class AttachmentApplicationForm(forms.ModelForm):
    class Meta:
        model = AttachmentApplication
        fields = [
            'student_name',
            'admission_number',
            'course',
            'host_organization',
            'start_date',
        ]
        widgets = {
            'student_name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter full name'}
            ),
            'admission_number': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'e.g. BIT/001/2026'}
            ),
            'course': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'e.g. BSc. Information Technology'}
            ),
            'host_organization': forms.Select(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'}
            ),
        }
