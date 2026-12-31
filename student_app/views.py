from django.shortcuts import render
from student_app.models import *
from django.shortcuts import render, redirect
from django.db.models import Q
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
    qs=None
    msg=''
    if request.method=='POST':
        search=request.POST.get('search')
        if search.isdigit():
            qs=Student.objects.filter(Q(student_id=search))
        elif search.isalpha():
            qs=Student.objects.filter(Q(name=search))
        if not qs.exists():
            msg="Student with credentials not Found ! "
            return render(request,'searchstudent.html',context={'msg':msg})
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
def findmarks(request):
    return render(request,'findmarks.html')
def results(request):
    if request.method=='POST':
        search=request.POST.get('search')
        qs=Marks.objects.filter(student_id_id=search)
        if qs.exists():
            response=render(request,'resultstable.html',context={'qs':qs})
            return response
        else:
            msg="Invalid Student ID"
            response=render(request,'resultstable.html',context={'msg':msg})
            return response
             

    # if qs.exists():
    #     return render(request,'resultstable.html',context={'qs':qs})
    # else:
    #     return render(request,'resultstable.html',context={'msg':msg})
    
        





