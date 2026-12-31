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
class Marks(models.Model):
    student_id=models.ForeignKey(Student,on_delete=models.CASCADE)
    maths=models.IntegerField()
    science=models.IntegerField()
    social=models.IntegerField()
    english=models.IntegerField()
    hindi=models.IntegerField()
    class Meta:
        db_table='Marks'
    def total_cal(self):
        total=self.maths+self.science+self.social+self.english+self.hindi
        return total
    def avg_cal(self):
        total=self.total_cal()
        avg=total/5
        return round(avg,2)
    def per_cal(self):
        total=self.total_cal()
        per=(total/500)*100
        return round(per,2)
    def grade_cal(self):
        per=self.per_cal()
        if per>90:
            return "A"
        elif 80<per<=90:
            return "B"
        elif 70<per<=80:
            return "C"
        elif 60<per<=70:
            return "D"
        elif 40<per<=60:
            return "E"
        else:
            return "F"
    def result_cal(self):
        if self.maths<40 or self.science<40 or self.social<40 or self.english<40 or self.hindi<40:
            return "Failed"
        else:
            return "Passed"
    

        
