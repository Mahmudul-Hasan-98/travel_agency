from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    travel_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))

    class Meta:
        model = Booking
        fields = ['full_name', 'email', 'phone_number', 'number_of_travelers', 'travel_date', 'special_request']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'number_of_travelers': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'special_request': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean_number_of_travelers(self):
        travelers = self.cleaned_data.get('number_of_travelers')
        if travelers is None or travelers < 1:
            raise forms.ValidationError("Travelers count must be at least 1.")
        return travelers