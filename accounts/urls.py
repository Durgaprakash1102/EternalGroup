from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [

    # Superuser registration
    path(
        "superuser-register/",
        views.superuser_register,
        name="superuser_register"
    ),

    path(
        "verify-superuser-otp/",
        views.verify_superuser_otp,
        name="verify_superuser_otp"
    ),

    path(
        "resend-superuser-otp/",
        views.resend_superuser_otp,
        name="resend_superuser_otp"
    ),

    # Authentication
    path(
        "login/",
        views.login_view,
        name="login"
    ),

    path(
        "logout/",
        views.logout_view,
        name="logout"
    ),

    # Password recovery
    path(
        "forgot-password/",
        views.forgot_password,
        name="forgot_password"
    ),

    path(
        "verify-reset-otp/",
        views.verify_reset_otp,
        name="verify_reset_otp"
    ),

    path(
        "reset-password/",
        views.reset_password,
        name="reset_password"
    ),

    path(
        "change-password/",
        views.change_password,
        name="change_password"
    ),

    # Dashboard
    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    # Employee management
    path(
        "employees/",
        views.employee_list,
        name="employee_list"
    ),

    path(
        "employees/add/",
        views.employee_create,
        name="employee_create"
    ),

    path(
        "employees/<int:pk>/edit/",
        views.employee_edit,
        name="employee_edit"
    ),

    path(
        "employees/<int:pk>/toggle-status/",
        views.employee_toggle_status,
        name="employee_toggle_status"
    ),
]