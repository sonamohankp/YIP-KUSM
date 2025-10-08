from django import forms
from .models import *

class Application_form(forms.ModelForm):
    class Meta:
        model=Web_form
        fields=['full_name','Email','Phone_number','Gender','Short_bio','Resume']
        widgets = {
            'Gender': forms.RadioSelect(choices=[
                ('Male', 'Male'),
                ('Female', 'Female'),
                ('Other', 'Other'),
            ]),

 
        }