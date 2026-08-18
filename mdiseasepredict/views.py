from django.shortcuts import render,redirect
from .models import *
import subprocess


def contactus(request):
	msg=""
	return render(request,"contact.html",{"msg":msg})

def index(request):
	msg=""
	if request.method=="POST":
		if UserRegister.objects.filter(phonenumber=request.POST["phone"],password=request.POST["password"]).exists():
			return subprocess.call("D:/multidiseaseprediction/SERVER1.bat")

		else:
			msg="Invalid mobile number or password"

	return render(request,"index.html",{"msg":msg})

def about(request):
	msg=""
	return render(request,"about.html",{"msg":msg})

def login(request):
	msg=""
	return render(request,"login.html",{"msg":msg})

def register(request):
	msg=""
	if request.method=="POST":
		if request.POST["password"]==request.POST["confirm_password"]:
			if UserRegister.objects.filter(phonenumber=request.POST["phone"]).exists():
				msg="Phone number already registered"
			else:
				ur=UserRegister()
				ur.fullname=request.POST["name"]
				ur.emailid=request.POST["email"]
				ur.phonenumber=request.POST["phone"]
				ur.gender=request.POST["gender"]
				ur.password=request.POST["password"]
				ur.save()
				msg="Registered successfully"
		else:
			msg="Passwords must match"
	return render(request,"register.html",{"msg":msg})
