from django.shortcuts import render,redirect
from hospital_app.models import DoctorDb,PatientDb
# Create your views here.

def add_doctor(request):
    return render(request, 'add_doctor.html')

def save_doctor(request):
    if request.method == "POST":
        name = request.POST.get("name")
        spec = request.POST.get("specialization")
        num = request.POST.get("phone")
        email = request.POST.get("email")
        address = request.POST.get("address")

        obj = DoctorDb(Name=name, Specialization=spec, Phone_number=num, Email=email, Address=address)
        obj.save()

        return redirect(add_doctor)

def add_patient(request):
    return render(request, "add_patient.html")

def save_patient(request):
    if request.method == "POST":
        name = request.POST.get("name")
        num = request.POST.get("phone")
        disease = request.POST.get("disease")
        dep = request.POST.get("department")
        doc = request.POST.get("doctor")
        adrs = request.POST.get("address")

        obj = PatientDb(Patient_name = name, Phone_number = num, Disease =disease, Department = dep, Doctor = doc, Address = adrs)
        obj.save()
        return redirect(add_patient)

def display_doctors(request):

    doctors = DoctorDb.objects.all()
    return render(request, "display_doctors.html", {'doctors':doctors})

def display_patients(request):
    patients = PatientDb.objects.all()
    return render(request, "display_patients.html", {'patients':patients});