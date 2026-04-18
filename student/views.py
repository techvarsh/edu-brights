from django.shortcuts import get_object_or_404, redirect, render

# Create your views here.

from .forms import StudentForm
from .models import Student


def student_list(request):
	students = Student.objects.all()
	return render(request, "student/student_list.html", {"students": students})


def student_create(request):
	form = StudentForm(request.POST or None)
	if request.method == "POST" and form.is_valid():
		form.save()
		return redirect("student_list")
	return render(request, "student/student_form.html", {"form": form, "title": "Add Student"})


def student_update(request, pk):
	student = get_object_or_404(Student, pk=pk)
	form = StudentForm(request.POST or None, instance=student)
	if request.method == "POST" and form.is_valid():
		form.save()
		return redirect("student_list")
	return render(request, "student/student_form.html", {"form": form, "title": "Edit Student"})


def student_delete(request, pk):
	student = get_object_or_404(Student, pk=pk)
	if request.method == "POST":
		student.delete()
		return redirect("student_list")
	return render(request, "student/student_confirm_delete.html", {"student": student})
