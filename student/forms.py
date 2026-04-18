from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "first_name",
            "last_name",
            "email",
            "roll_number",
            "phone",
            "address",
            "teacher",
            "date_of_birth",
            "course",
            "date_of_joining",
            "course_duration",
            "total_fee",
            "payment_option",
            "installment_details",
        ]
        widgets = {
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "date_of_joining": forms.DateInput(attrs={"type": "date"}),
            "address": forms.Textarea(attrs={"rows": 3}),
	        "installment_details": forms.Textarea(attrs={"rows": 3}),
        }
