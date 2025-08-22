from django.shortcuts import render
from .models import Student, Enrollment

# Create your views here.

def student_list(request):
    students = Student.objects.all()
    enrollments= Enrollment.objects.select_related('student').all()

    context={
        'students' : students,
        'enrollments': enrollments,
    }

    return render(request, 'student_list.html',context)