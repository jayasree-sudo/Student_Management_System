from django.shortcuts import render
from student_app.models import Student
from django.shortcuts import render, redirect
# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')
def home(request):
    return render(request,'home.html')
def Addstudent(request):
    if request.method=="POST":
        msg=''
        student_id=request.POST.get('student_id')
        name=request.POST.get('name')
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        course=request.POST.get('course')
        address=request.POST.get('address')                             
        qs=Student.objects.create(student_id=student_id,
        name=name,age=age,gender=gender,email=email,phone=phone,course=course,address=address)
        return render(request,'add_student.html',context={'msg':'Student Created Successfully'})
    return render(request, 'add_student.html')
def viewstudent(request):
    qs=Student.objects.all()
    return render(request,'viewstudent.html',context={'qs':qs})
def searchstudent(request):
    search=request.POST.get('student_id')
    qs=Student.objects.filter(student_id=search)
    return render(request,'searchstudent.html',context={'qs':qs})
def editstudent(request,student_id):
    s=Student.objects.get(student_id=student_id)
    return render(request, 'updatestudent.html',context={'s':s})
def updatestudent(request):
    if request.method=="POST":
        student_id=request.POST.get('student_id')
        name=request.POST.get('name')
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        course=request.POST.get('course')
        address=request.POST.get('address')
        Student.objects.filter(student_id=student_id).update(student_id=student_id,
        name=name,age=age,gender=gender,email=email,phone=phone,course=course,address=address)
        return render(request,'add_student.html',context={'msg':'Student details Updated!'})
    return render(request,"add_student.html")

def deletestudent(request,student_id):
    if student_id!=0:
        Student.objects.get(student_id=student_id).delete()
        return render(request,'viewstudent.html',context={'msg':'Student record Deleted!'})
    return render(request, 'viewstudent.html')



