
from django.contrib import admin

from .models import EmployeeProfile, EmailOTP


@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):

    list_display = (
        "employee_id",
        "user",
        "role",
        "designation",
        "department",
        "email_verified",
        "created_at",
    )

    list_filter = (
        "role",
        "email_verified",
        "created_at",
    )

    search_fields = (
        "employee_id",
        "user__username",
        "user__first_name",
        "user__last_name",
        "user__email",
        "designation",
        "department",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


@admin.register(EmailOTP)
class EmailOTPAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "purpose",
        "expires_at",
        "attempts",
        "is_used",
        "created_at",
    )

    list_filter = (
        "purpose",
        "is_used",
        "created_at",
    )

    search_fields = (
        "user__username",
        "user__email",
    )

    readonly_fields = (
        "otp_hash",
        "created_at",
    )
