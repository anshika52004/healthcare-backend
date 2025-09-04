from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator

class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=255)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'name']

    def __str__(self):
        return self.email
    
class Patient(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='patients')
    name=models.CharField(max_length=255)
    date_of_birth = models.DateField()
    gender=models.CharField(max_length=1, choices=GENDER_CHOICES)
    contact_number = models.CharField(max_length=15)
    aaddress=models.TimeField()
    medical_history=models.TextField(blank=True, null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
    
class Doctor(models.Model):
    SPECIALIZATION_CHOICES = [
        ('CARDIOLOGY', 'Cardiology'),
        ('DERMATOLOGY', 'Dermatology'),
        ('NEUROLOGY', 'Neurology'),
        ('PEDIATRICS', 'Pediatrics'),
        ('ORTHOPEDICS', 'Orthopedics'),
        ('GYNECOLOGY', 'Gynecology'),
        ('PSYCHIATRY', 'Psychiatry'),
        ('GENERAL', 'General Medicine'),
    ]

    user=models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctors')
    name=models.CharField(max_length=255)
    specialization=models.CharField(max_length=50, choices=SPECIALIZATION_CHOICES)
    contact_number=models.CharField(max_length=15)
    email=models.EmailField(unique=True)
    license_number=models.CharField(max_length=50, unique=True)
    experience_years=models.PositiveIntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Dr. {self.name} - {self.specialization}"
    
class PatientDoctorMapping(models.Model):
    patient=models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='doctor_mappings')
    doctor=models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patient_mappings')
    assigned_date=models.DateField(auto_now_add=True)
    notes=models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('patient', 'doctor')
        ordering = ['-assigned_date']

    def __str__(self):
        return f"{self.patient.name} - Dr. {self.doctor.name}"
    

