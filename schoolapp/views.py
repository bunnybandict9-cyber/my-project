from pyexpat.errors import messages
from urllib import request

from django.shortcuts import render,redirect,get_object_or_404
from . forms import StudentForm, RegisterForm
from . models import Student

# Create your views here.
def index(request):
    return render(request,'users/index.html')
#crud
#c-create
def create_student(request):
    form=StudentForm(request.POST or None)

    if request.method =='POST':
        if form.is_valid():
            form.save()
            return redirect ('students')

    return render(request,'admin/studentform.html',{'form':form})
#r-read data from database
def students(request):
    records=Student.objects.all
    return render(request,'admin/admindashboard.html',{'records':records})
#u-update existing record
def update_student(request,id):
    student=get_object_or_404(Student,pk=id)
    form=StudentForm(request.POST or None,instance=student)

    if request.method=='POST':
        if form.is_valid():
            form.save()
            messages.success(request, "student updated successfully")
            return redirect('students')
    
    return render(request,'admin/studentform.html',{'form':form})

#REGISTER
def register_user(request):
    if request.method=='POST':
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        
    else:
        form=RegisterForm()

    return render(request,'users/register.html',{'form':form})

#LOGIN
def login_user(request):
    return render(request,'users/login.html')