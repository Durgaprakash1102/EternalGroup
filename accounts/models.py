from django.db import models
from django.contrib.auth.models import User


class EmployeeProfile(models.Model):

    ROLE_CHOICES = [
        ("SUPERUSER", "Superuser"),
        ("EMPLOYEE", "Employee"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="employee_profile"
    )

    employee_id = models.CharField(
        max_length=30,
        unique=True,
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    designation = models.CharField(
        max_length=150,
        blank=True
    )

    department = models.CharField(
        max_length=150,
        blank=True
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="EMPLOYEE"
    )

    email_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.user.get_full_name() or self.user.username

    @property
    def is_superuser(self):
        return self.user.is_superuser


class EmailOTP(models.Model):

    PURPOSE_CHOICES = [
        ("REGISTER", "Registration"),
        ("PASSWORD_RESET", "Password Reset"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="email_otps"
    )

    otp_hash = models.CharField(max_length=256)

    purpose = models.CharField(
        max_length=30,
        choices=PURPOSE_CHOICES
    )

    expires_at = models.DateTimeField()

    attempts = models.PositiveIntegerField(default=0)

    is_used = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.email} - {self.purpose}"