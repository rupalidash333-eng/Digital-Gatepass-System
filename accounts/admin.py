from django.contrib import admin
from .models import Student

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_number', 'department', 'semester', 'phone_number', 'email')
    search_fields = ('name', 'roll_number', 'email')
    list_filter = ('department', 'semester')