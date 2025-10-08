from django.db import models

# Create your models here.
class Web_form(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    full_name=models.CharField(max_length=15)
    Email=models.EmailField()
    Phone_number=models.CharField(max_length=15)

    Gender=models.CharField(max_length=15,choices=GENDER_CHOICES)
    Short_bio=models.TextField()
    Resume=models.FileField(upload_to='resume/')