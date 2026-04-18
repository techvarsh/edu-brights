from django import forms

from .models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = [
            "first_name",
            "last_name",
            "email",
            "phone",
            "address",
            "specializations",
            "date_of_joining",
        ]
        widgets = {
            "date_of_joining": forms.DateInput(attrs={"type": "date"}),
            "address": forms.Textarea(attrs={"rows": 3}),
	        "specializations": forms.CheckboxSelectMultiple(),
        }