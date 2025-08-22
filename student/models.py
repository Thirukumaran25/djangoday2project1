from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField()
    age = models.IntegerField()
    gender = models.CharField()
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course_name = models.CharField()
    status = models.CharField(choices=[('enrolled','Enrolled'),
                                       ('waitlist','Waitlist'),
                                       ('dropped','Dropped'),
                                       ],
                                        default='enrolled' )
    
    def __str__(self):
        return f"{self.student.name} - {self.course_name}"