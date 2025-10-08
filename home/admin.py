from django.contrib import admin
from .models import Web_form

admin.site.register(Web_form)
class WebFormAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'Email', 'Phone_number', 'DOB', 'Gender', 'Short_bio', 'Resume')
    list_filter = ('Gender',)
    search_fields = ('full_name', 'Email', 'Phone_number')
