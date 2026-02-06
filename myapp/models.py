from django.db import models

# Create your models here.

<<<<<<< HEAD
from django.db import models
class Passenger(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    # Passenger Information
    full_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    nationality = models.CharField(max_length=50)

    # Contact Information
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    po_box_address = models.CharField(max_length=100, blank=True)
    emergency_phone_number = models.CharField(max_length=15)

    # Flight Information
    passport_number = models.CharField(max_length=20)
    visa_document = models.FileField(upload_to='visa_documents/')
    departure_city = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)

    def __str__(self):
        return self.full_name
=======

class StudentApplication(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female')
    ]

    COURSES = [
        ("Certificate in Health Science", "Certificate in Health Science"),
        ("Certificate in Applied Technology", "Certificate in Applied Technology"),
        ("Bachelor of Information Technology", "Bachelor of Information Technology"),
        ("Bachelor in Business Technology", "Bachelor in Business Technology"),
        ("Master of Public Health", "Master of Public Health"),
    ]

    ENTRY_SCHEMES = [
        ("A-Level certificate", "A-Level certificate"),
        ("Adult/Mature Learning", "Adult/Mature Learning"),
        ("Certificate", "Certificate"),
        ("Diploma", "Diploma"),
        ("Bachelors", "Bachelors"),
    ]

    INTAKES = [
        ("January Intake", "January Intake"),
        ("May Intake", "May Intake"),
        ("August Intake", "August Intake"),
    ]

    SPONSORSHIP_OPTIONS = [
        ("Private", "Private"),
        ("Government", "Government"),
        ("Bursary", "Bursary"),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    course = models.CharField(max_length=100, choices=COURSES)
    entry_scheme = models.CharField(max_length=50, choices=ENTRY_SCHEMES)
    intake = models.CharField(max_length=50, choices=INTAKES)
    sponsorship = models.CharField(max_length=50, choices=SPONSORSHIP_OPTIONS)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="Male")
    dob = models.DateField()
    residence = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
>>>>>>> d86394519a11ed76f674f6505314aff9d2f209ad
