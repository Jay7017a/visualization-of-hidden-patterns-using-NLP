from django.db import models
from django.core.validators import RegexValidator, EmailValidator
from django.utils import timezone

class UserRegistrationModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    username = models.CharField(max_length=50, unique=True)
    mobile = models.CharField(
        max_length=15,
        validators=[RegexValidator(regex=r'^\+?\d{10,15}$', message="Enter a valid mobile number.")]
    )
    password = models.CharField(max_length=128)  # store hashed password (optional with make_password)
    state = models.CharField(max_length=50)

    # Optional fields for better tracking
    status = models.CharField(max_length=20, default='Pending')  # or use BooleanField for is_approved
    date_registered = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} ({self.username})"
