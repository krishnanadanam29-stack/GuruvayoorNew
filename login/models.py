from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.contrib.auth import get_user_model
from django.utils import timezone
from django import forms

# Custom user manager
class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)

# Custom user model
class User(AbstractUser):
    email = models.EmailField(unique=True)  
    phone = models.CharField(max_length=15, null=True, blank=True)
    fullname = models.CharField(max_length=100, null=True, blank=True)
    profile = models.ImageField(upload_to="profile/")
    username = None

    objects = CustomUserManager()

    class Meta:
        db_table = 'user'

    def __str__(self):
        return self.fullname

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

class Employee(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee')
    email = models.EmailField(unique=True)
    fullname = models.CharField(max_length=150, null=True, blank=True)
    phone = models.CharField(max_length=50, null=True, blank=True)
    profile = models.ImageField(upload_to="profile/")
    password = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.fullname or self.email

class Task(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Overdue', 'Overdue'),
    ]

    # user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    assigned_to = models.ForeignKey('Employee', on_delete=models.CASCADE)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.assigned_to.fullname}"

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    feedback = models.CharField(max_length=150)  # keep it as CharField if you prefer a limit
    created_at = models.DateTimeField(auto_now_add=True)
    reply = models.TextField(blank=True, null=True)  # allows admin replies

    def __str__(self):
        return f"Feedback from {self.user.fullname} on {self.created_at.strftime('%Y-%m-%d')}"

class Vazhipaadu(models.Model):
    name = models.CharField(max_length=150)
    price = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

class Star(models.Model):
    name = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)

class CreditCardPayment(models.Model):
    PAYMENT_STATUS_CHOICES = [
        ('Initiated', 'Initiated'),
        ('Success', 'Success'),
        ('Failed', 'Failed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    card_holder_name = models.CharField(max_length=255)
    card_number_last4 = models.CharField(max_length=4) 
    cvv = models.CharField(max_length=3, null=True)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=10, choices=PAYMENT_STATUS_CHOICES, default='Initiated')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"CreditCardPayment by {self.user.fullname} - {self.status}"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    Vazhipaadu = models.ForeignKey(Vazhipaadu, on_delete=models.CASCADE)
    Star = models.ForeignKey(Star, on_delete=models.CASCADE)
    date = models.DateField()
    payment = models.ForeignKey(CreditCardPayment, on_delete=models.CASCADE, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)  # ✅ Add this if you want to store it

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.Vazhipaadu.price  # Automatically calculate
        super().save(*args, **kwargs)



class Thozhuka(models.Model):
    TIME_SLOT_CHOICES = [
        ("09:00", "09:00 AM - 10:00 AM"),
        ("10:00", "10:00 AM - 11:00 AM"),
        ("11:00", "11:00 AM - 12:00 PM"),
        ("16:00", "04:00 PM - 05:00 PM"),
        ("17:00", "05:00 PM - 06:00 PM"),
        ("18:00", "06:00 PM - 07:00 PM"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    time_slot = models.CharField(max_length=30, choices=TIME_SLOT_CHOICES, default="09:00")

    def __str__(self):
        return f"{self.user.fullname} - {self.date} {self.time_slot}"

class Kalabham(models.Model):
    image = models.ImageField(upload_to="kalabham/")
    name = models.CharField(max_length=150)
    date = models.DateField(auto_now_add=True)
