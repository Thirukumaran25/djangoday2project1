from django.contrib import admin
from .models import Student, Enrollment

# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
    search_fields=('name', 'email')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display= ('course_name','student','status')
    list_filter= ('status',)
    search_fields=('student__name','course_name')
