from django.contrib import admin

# Register your models here.
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
	list_display = (
	    "roll_number",
	    "first_name",
	    "last_name",
	    "email",
	    "course",
	    "teacher",
	    "date_of_joining",
	    "payment_option",
	)
	search_fields = ("first_name", "last_name", "email", "roll_number")
	list_filter = ("course", "payment_option", "date_of_joining", "teacher")
