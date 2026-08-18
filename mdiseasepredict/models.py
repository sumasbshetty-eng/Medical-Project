from django.db import models

class UserRegister(models.Model):
	fullname=models.CharField(max_length=100,default="")
	emailid=models.CharField(max_length=100,default="")
	phonenumber=models.CharField(max_length=100,default="")
	gender=models.CharField(max_length=100,default="")
	password=models.CharField(max_length=100,default="")
	