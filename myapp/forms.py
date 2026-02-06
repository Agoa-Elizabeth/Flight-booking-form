from django import forms
<<<<<<< HEAD
from .models import Passenger

class PassengerForm(forms.ModelForm):
    class Meta:
        model = Passenger
        fields = '__all__'
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        # Additional custom validations (if needed)
        return cleaned_data
=======
from .models import StudentApplication
from datetime import date
from django.core.exceptions import ValidationError

class StudentApplicationForm(forms.ModelForm):
    class Meta:
        model = StudentApplication
        fields = '__all__'
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_first_name(self):
        name = self.cleaned_data['first_name']
        if not (3 <= len(name) <= 50):
            raise ValidationError("First name must be between 3 and 50 characters.")
        return name

    def clean_last_name(self):
        name = self.cleaned_data['last_name']
        if not (3 <= len(name) <= 50):
            raise ValidationError("Last name must be between 3 and 50 characters.")
        return name

    def clean_residence(self):
        res = self.cleaned_data['residence']
        if not (2 <= len(res) <= 255):
            raise ValidationError("Residence must be between 2 and 255 characters.")
        return res

    def clean_dob(self):
        dob = self.cleaned_data['dob']
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        if dob >= today:
            raise ValidationError("Date of birth must be before today.")
        if age < 18:
            raise ValidationError("You must be at least 18 years old.")
        return dob
>>>>>>> d86394519a11ed76f674f6505314aff9d2f209ad
