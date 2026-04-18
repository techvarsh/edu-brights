from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from student.models import Student
from teacher.models import Teacher


@login_required
def dashboard(request):
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    recent_students = Student.objects.order_by('-created_at')[:5]

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'recent_students': recent_students,
    }
    return render(request, 'dashboard.html', context)