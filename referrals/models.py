from django.db import models

class Referral(models.Model):
    STATUS_CHOICES = [
        ('Referred', 'Referred'),
        ('Completed', 'Completed'),
        ('Rejected', 'Rejected'),
    ]
    referral_code = models.CharField(max_length=20, unique=True, blank=True)
    patient_name = models.CharField(max_length=100)
    community = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    age = models.IntegerField(null=True, blank=True)
    symptoms = models.TextField(blank=True)
    prescription = models.TextField(blank=True)
    is_serious = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Referred')
    feedback = models.TextField(blank=True)
    follow_up_done = models.BooleanField(default=False)
    ambulance_reached_at = models.DateTimeField(null=True, blank=True)
    ambulance_lat = models.CharField(max_length=50, blank=True)
    ambulance_lon = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.referral_code:
            import random
            self.referral_code = f"CHW-{random.randint(1000, 9999)}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient_name} - {self.referral_code}"

class StaffOnDuty(models.Model):
    ROLE_CHOICES = [
        ('Nurse', 'Nurse'),
        ('Doctor', 'Doctor'),
        ('CHW', 'CHW'),
        ('Midwife', 'Midwife'),
        ('Pharmacist', 'Pharmacist'),
    ]
    SHIFT_CHOICES = [
        ('Morning', 'Morning'),
        ('Afternoon', 'Afternoon'),
        ('Night', 'Night'),
        ('24 Hours', '24 Hours'),
    ]
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Nurse')
    shift = models.CharField(max_length=20, choices=SHIFT_CHOICES, default='Morning')
    is_on_duty = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50, blank=True)
    for_disease = models.CharField(max_length=100, blank=True)
    stock = models.IntegerField(default=0)
    price = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Prescription(models.Model):
    referral = models.ForeignKey(Referral, on_delete=models.CASCADE, related_name='prescription_items')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    dosage_instructions = models.CharField(max_length=200, blank=True)
    prescribed_by = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.referral.patient_name} - {self.medicine.name}"