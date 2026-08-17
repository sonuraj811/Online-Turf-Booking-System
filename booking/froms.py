from django import forms
from .models import TurfDetails

class TurfDetailsForm(forms.ModelForm):
    
    class Meta:
        model = TurfDetails
        fields = '__all__'