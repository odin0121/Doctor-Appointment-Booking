from django.shortcuts import render
from .models import Departments,Doctors
from .forms import BookingForm,RegisterForm
# Create your views here.

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')



def departments(request):
    dict_dept={
        'dept':Departments.objects.all()
    }
    return render(request,'departments.html',dict_dept)


def booking(request):
    if request.method=="POST":
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'confirmation.html')
    form=BookingForm()
    dict_form={
        'form':form
    }
    return render(request,'booking.html',dict_form)

def doctors(request):
    dict_doc={
        'doctors':Doctors.objects.all()
    }
    return render(request,'doctors.html',dict_doc)

def contact(request):
    return render(request,'contact.html')

def register(request):
    if request.method=="POST":
        form1=RegisterForm(request.POST)
        if form1.is_valid():
            form1.save()
            return render(request,'registersuccess.html')
    form1=RegisterForm()
    dict_form1={
        'form1':form1
    }
    return render(request,'register.html',dict_form1)