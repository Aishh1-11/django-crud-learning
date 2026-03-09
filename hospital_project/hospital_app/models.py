from django.db import models

# Create your models here.
class DoctorDb(models.Model):

    Name = models.CharField(max_length=100,null=True,blank=True)
    Specialization = models.CharField(max_length=100,null=True,blank=True)
    Phone_number = models.IntegerField(null=True,blank=True)
    Email = models.EmailField(null=True,blank=True)
    Address = models.CharField(max_length=100,null=True,blank=True)

class PatientDb(models.Model):
    Patient_name = models.CharField(max_length=100,null=True,blank=True)
    Phone_number = models.IntegerField(null=True,blank=True)
    Disease = models.CharField(max_length=100,null=True,blank=True)
    Department = models.CharField(max_length=100,null=True,blank=True)
    Doctor = models.CharField(max_length=100,null=True,blank=True)
    Address = models.CharField(max_length=100,null=True,blank=True)

