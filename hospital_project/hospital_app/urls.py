from django.urls import path

from hospital_app import views

urlpatterns = [
    path("add_doctor/", views.add_doctor, name = "add_doctor"),
    path("save_doctor/", views.save_doctor, name = "save_doctor"),
    path("add_patient/", views.add_patient, name = 'add_patient' ),
    path("save_patient/", views.save_patient, name = "save_patient"),
    path("display_doctors/", views.display_doctors, name = "display_doctors"),
    path("display_patients/", views.display_patients, name = "display_patients"),
]

