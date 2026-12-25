from django.db import models

# Create your models here.
class Student(models.Model):
    student_id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    gender=models.CharField(max_length=10)
    email=models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    course=models.CharField(max_length=100)
    address=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table="student"