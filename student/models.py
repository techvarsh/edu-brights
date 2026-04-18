from django.db import models

# Create your models here.


class Student(models.Model):
	first_name = models.CharField(max_length=100)
	last_name = models.CharField(max_length=100, blank=True)
	email = models.EmailField(unique=True)
	roll_number = models.CharField(max_length=20, unique=True)
	phone = models.CharField(max_length=20, blank=True)
	address = models.TextField(blank=True)
	date_of_birth = models.DateField(blank=True, null=True)
	teacher = models.ForeignKey(
	    "teacher.Teacher",
	    blank=True,
	    null=True,
	    on_delete=models.SET_NULL,
	    related_name="students",
	)

	COURSE_CHOICES = [
	    ("full_stack_python", "Full Stack with Python"),
	    ("mern_full_stack", "MERN Full Stack"),
	    ("java_developer", "Java Developer"),
	    ("c_cpp", "C/C++"),
	    ("python_developer", "Python Developer"),
	    ("web_designer", "Web Designer"),
	    ("data_science", "Data Science"),
	    ("ui_ux", "UI/UX Designer"),
	]

	PAYMENT_CHOICES = [
	    ("one_time", "One-time payment"),
	    ("installment", "Installment"),
	]

	course = models.CharField(max_length=50, choices=COURSE_CHOICES, default="full_stack_python")
	date_of_joining = models.DateField(blank=True, null=True)
	course_duration = models.CharField(max_length=100, blank=True)
	total_fee = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
	payment_option = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default="one_time")
	installment_details = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["roll_number", "first_name", "last_name"]

	def __str__(self):
		return f"{self.first_name} {self.last_name}".strip()
