import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import (
    login,
    logout,
    update_session_auth_hash,
)
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db import transaction
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import EmployeeProfile, EmailOTP

from .forms import (
    SuperuserRegisterForm,
    LoginForm,
    OTPForm,
    ForgotPasswordForm,
    ResetPasswordForm,
    EmployeeForm,
)

from .decorators import superuser_required


# ==========================================================
# COMMON HELPERS
# ==========================================================

def get_or_create_profile(user):

    profile, _ = EmployeeProfile.objects.get_or_create(
        user=user,
        defaults={
            "role": "SUPERUSER" if user.is_superuser else "EMPLOYEE",
            "email_verified": user.is_superuser,
        }
    )

    expected_role = (
        "SUPERUSER" if user.is_superuser else "EMPLOYEE"
    )

    if profile.role != expected_role:

        profile.role = expected_role

        profile.save(update_fields=["role"])

    return profile


# ==========================================================
# SEND OTP
# ==========================================================

def send_otp(user, purpose="PASSWORD_RESET"):

    if purpose not in ("REGISTER", "PASSWORD_RESET"):
        raise ValueError("Invalid OTP purpose.")

    EmailOTP.objects.filter(
        user=user,
        purpose=purpose,
        is_used=False
    ).update(is_used=True)

    otp = f"{secrets.randbelow(1000000):06d}"

    record = EmailOTP.objects.create(
        user=user,
        otp_hash=make_password(otp),
        purpose=purpose,
        expires_at=timezone.now() + timedelta(minutes=5),
    )

    if purpose == "REGISTER":

        subject = "Verify Your Eternal Group Administrator Account"

        purpose_text = "email verification"

    else:

        subject = "Eternal Group Password Reset OTP"

        purpose_text = "password reset"

    body = (
        f"Hello {user.first_name or user.username},\n\n"
        f"Your OTP for {purpose_text} is: {otp}\n\n"
        "This OTP is valid for 5 minutes.\n"
        "Do not share this OTP with anyone.\n\n"
        "Regards,\n"
        "Eternal Group"
    )

    try:

        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False,
        )

    except Exception:

        record.delete()

        raise

    return record


# ==========================================================
# VERIFY OTP
# ==========================================================

def verify_otp_record(user, purpose, otp):

    record = EmailOTP.objects.filter(
        user=user,
        purpose=purpose,
        is_used=False,
        expires_at__gt=timezone.now(),
    ).order_by("-created_at").first()

    if not record:
        return False

    if record.attempts >= 5:

        record.is_used = True

        record.save(update_fields=["is_used"])

        return False

    record.attempts += 1

    record.save(update_fields=["attempts"])

    if check_password(otp, record.otp_hash):

        record.is_used = True

        record.save(update_fields=["is_used"])

        return True

    return False


# ==========================================================
# SUPERUSER REGISTRATION
# ==========================================================

def superuser_register(request):

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if User.objects.filter(is_superuser=True).exists():

        messages.error(
            request,
            "Superuser registration is already closed."
        )

        return redirect("accounts:login")

    if request.method == "POST":

        form = SuperuserRegisterForm(request.POST)

        if form.is_valid():

            user = None

            try:

                with transaction.atomic():

                    user = User.objects.create_user(
                        username=form.cleaned_data["username"],
                        email=form.cleaned_data["email"],
                        password=form.cleaned_data["password"],
                        first_name=form.cleaned_data["first_name"],
                        last_name=form.cleaned_data["last_name"],
                        is_active=False,
                    )

                    send_otp(user, "REGISTER")

                request.session["pending_superuser_id"] = user.pk

                messages.success(
                    request,
                    "Verification OTP sent to your email."
                )

                return redirect(
                    "accounts:verify_superuser_otp"
                )

            except Exception as error:

                if user and user.pk:
                    user.delete()

                print("SUPERUSER REGISTRATION ERROR:", error)

                messages.error(
                    request,
                    "Unable to send verification OTP. "
                    "Please check your email configuration."
                )

        else:

            messages.error(
                request,
                "Please correct the registration details and CAPTCHA."
            )

    else:

        form = SuperuserRegisterForm()

    return render(
        request,
        "accounts/superuser_register.html",
        {"form": form}
    )


# ==========================================================
# VERIFY SUPERUSER OTP
# ==========================================================

def verify_superuser_otp(request):

    user_id = request.session.get("pending_superuser_id")

    if not user_id:
        return redirect("accounts:superuser_register")

    user = get_object_or_404(
        User,
        pk=user_id,
        is_active=False,
        is_superuser=False
    )

    if request.method == "POST":

        form = OTPForm(request.POST)

        if form.is_valid():

            if verify_otp_record(
                user,
                "REGISTER",
                form.cleaned_data["otp"]
            ):

                try:

                    with transaction.atomic():

                        if User.objects.filter(
                            is_superuser=True
                        ).exists():

                            messages.error(
                                request,
                                "Superuser registration is already closed."
                            )

                            return redirect("accounts:login")

                        user.is_active = True
                        user.is_staff = True
                        user.is_superuser = True

                        user.save(update_fields=[
                            "is_active",
                            "is_staff",
                            "is_superuser"
                        ])

                        EmployeeProfile.objects.update_or_create(
                            user=user,
                            defaults={
                                "role": "SUPERUSER",
                                "email_verified": True,
                            }
                        )

                    request.session.pop(
                        "pending_superuser_id",
                        None
                    )

                    messages.success(
                        request,
                        "Email verified successfully. "
                        "Your administrator account is active."
                    )

                    return redirect("accounts:login")

                except Exception as error:

                    print("SUPERUSER ACTIVATION ERROR:", error)

                    messages.error(
                        request,
                        "Unable to activate your account."
                    )

            else:

                messages.error(
                    request,
                    "Invalid or expired OTP. Please try again."
                )

        else:

            messages.error(
                request,
                "Please enter a valid six-digit OTP."
            )

    else:

        form = OTPForm()

    return render(
        request,
        "accounts/verify_superuser_otp.html",
        {
            "form": form,
            "email": user.email,
        }
    )


# ==========================================================
# RESEND SUPERUSER OTP
# ==========================================================

@require_POST
def resend_superuser_otp(request):

    user_id = request.session.get("pending_superuser_id")

    if not user_id:
        return redirect("accounts:superuser_register")

    user = get_object_or_404(
        User,
        pk=user_id,
        is_active=False,
        is_superuser=False
    )

    try:

        send_otp(user, "REGISTER")

        messages.success(
            request,
            "A new verification OTP has been sent."
        )

    except Exception as error:

        print("RESEND OTP ERROR:", error)

        messages.error(
            request,
            "Unable to resend OTP."
        )

    return redirect("accounts:verify_superuser_otp")


# ==========================================================
# LOGIN
# ==========================================================

def login_view(request):

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":

        form = LoginForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            get_or_create_profile(user)

            messages.success(
                request,
                f"Welcome back, {user.first_name or user.username}!"
            )

            return redirect("accounts:dashboard")

        messages.error(
            request,
            "Login failed. Check your username/email, password and CAPTCHA."
        )

    else:

        form = LoginForm(request)

    return render(
        request,
        "accounts/login.html",
        {"form": form}
    )


# ==========================================================
# LOGOUT
# ==========================================================

@require_POST
def logout_view(request):

    logout(request)

    messages.success(
        request,
        "You have logged out successfully."
    )

    return redirect("main:home")


# ==========================================================
# FORGOT PASSWORD
# ==========================================================

def forgot_password(request):

    if request.method == "POST":

        form = ForgotPasswordForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data["email"]

            user = User.objects.filter(
                email__iexact=email,
                is_active=True
            ).first()

            if user:

                try:

                    send_otp(user, "PASSWORD_RESET")

                    request.session["reset_user_id"] = user.pk

                    request.session.pop(
                        "reset_otp_verified",
                        None
                    )

                except Exception as error:

                    print("PASSWORD OTP ERROR:", error)

                    messages.error(
                        request,
                        "Unable to send OTP. Please try again."
                    )

                    return redirect("accounts:forgot_password")

                messages.success(
                    request,
                    "A verification OTP has been sent."
                )

                return redirect("accounts:verify_reset_otp")

            messages.success(
                request,
                "If an active account exists for that email, "
                "a verification OTP will be sent."
            )

            return redirect("accounts:forgot_password")

        messages.error(
            request,
            "Enter a valid email address and solve the CAPTCHA."
        )

    else:

        form = ForgotPasswordForm()

    return render(
        request,
        "accounts/forgot_password.html",
        {"form": form}
    )


# ==========================================================
# VERIFY RESET OTP
# ==========================================================

def verify_reset_otp(request):

    user_id = request.session.get("reset_user_id")

    if not user_id:
        return redirect("accounts:forgot_password")

    user = get_object_or_404(
        User,
        pk=user_id,
        is_active=True
    )

    if request.method == "POST":

        form = OTPForm(request.POST)

        if form.is_valid():

            if verify_otp_record(
                user,
                "PASSWORD_RESET",
                form.cleaned_data["otp"]
            ):

                request.session["reset_otp_verified"] = True

                return redirect("accounts:reset_password")

            messages.error(
                request,
                "Invalid or expired OTP."
            )

        else:

            messages.error(
                request,
                "Please enter a valid six-digit OTP."
            )

    else:

        form = OTPForm()

    return render(
        request,
        "accounts/verify_reset_otp.html",
        {"form": form}
    )


# ==========================================================
# RESET PASSWORD
# ==========================================================

def reset_password(request):

    user_id = request.session.get("reset_user_id")

    verified = request.session.get("reset_otp_verified")

    if not user_id or not verified:
        return redirect("accounts:forgot_password")

    user = get_object_or_404(
        User,
        pk=user_id,
        is_active=True
    )

    if request.method == "POST":

        form = ResetPasswordForm(user, request.POST)

        if form.is_valid():

            form.save()

            request.session.pop("reset_user_id", None)

            request.session.pop("reset_otp_verified", None)

            messages.success(
                request,
                "Password reset successfully. Please log in."
            )

            return redirect("accounts:login")

        messages.error(
            request,
            "Please correct the new password details."
        )

    else:

        form = ResetPasswordForm(user)

    return render(
        request,
        "accounts/reset_password.html",
        {"form": form}
    )


# ==========================================================
# CHANGE PASSWORD
# ==========================================================

@login_required
def change_password(request):

    if request.method == "POST":

        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(request, user)

            messages.success(
                request,
                "Your password has been changed successfully."
            )

            return redirect("accounts:dashboard")

        messages.error(
            request,
            "Password change failed. Check your current password "
            "and new password requirements."
        )

    else:

        form = PasswordChangeForm(request.user)

    return render(
        request,
        "accounts/change_password.html",
        {"form": form}
    )


# ==========================================================
# DASHBOARD
# ==========================================================

@login_required
def dashboard(request):

    profile = get_or_create_profile(request.user)

    context = {
        "profile": profile,
        "is_superuser": request.user.is_superuser,

        "employees": EmployeeProfile.objects.filter(
            user__is_superuser=False
        ).count(),

        "active_employees": EmployeeProfile.objects.filter(
            user__is_superuser=False,
            user__is_active=True
        ).count(),
    }

    return render(
        request,
        "accounts/dashboard.html",
        context
    )


# ==========================================================
# EMPLOYEE LIST
# ==========================================================

@superuser_required
def employee_list(request):

    employees = EmployeeProfile.objects.select_related(
        "user"
    ).filter(
        user__is_superuser=False
    ).order_by("-created_at")

    search = request.GET.get("search", "").strip()

    if search:

        employees = employees.filter(
            Q(user__username__icontains=search) |
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(user__email__icontains=search) |
            Q(employee_id__icontains=search)
        )

    return render(
        request,
        "accounts/employee_list.html",
        {
            "employees": employees,
            "search": search,
        }
    )


# ==========================================================
# CREATE EMPLOYEE
# ==========================================================

@superuser_required
def employee_create(request):

    if request.method == "POST":

        form = EmployeeForm(request.POST)

        if form.is_valid():

            try:

                with transaction.atomic():

                    user = form.save_user()

                    profile = form.save(commit=False)

                    profile.user = user
                    profile.role = "EMPLOYEE"
                    profile.email_verified = True

                    profile.save()

                messages.success(
                    request,
                    "Employee account created successfully."
                )

                return redirect("accounts:employee_list")

            except Exception as error:

                print("EMPLOYEE CREATE ERROR:", error)

                messages.error(
                    request,
                    "Unable to create employee account."
                )

        else:

            messages.error(
                request,
                "Please correct the employee details."
            )

    else:

        form = EmployeeForm()

    return render(
        request,
        "accounts/employee_form.html",
        {
            "form": form,
            "title": "Add Employee",
        }
    )


# ==========================================================
# EDIT EMPLOYEE
# ==========================================================

@superuser_required
def employee_edit(request, pk):

    profile = get_object_or_404(
        EmployeeProfile.objects.select_related("user"),
        pk=pk,
        user__is_superuser=False
    )

    if request.method == "POST":

        form = EmployeeForm(
            request.POST,
            instance=profile,
            user=profile.user
        )

        if form.is_valid():

            try:

                with transaction.atomic():

                    user = form.save_user()

                    updated_profile = form.save(commit=False)

                    updated_profile.user = user
                    updated_profile.role = "EMPLOYEE"

                    updated_profile.save()

                messages.success(
                    request,
                    "Employee updated successfully."
                )

                return redirect("accounts:employee_list")

            except Exception as error:

                print("EMPLOYEE UPDATE ERROR:", error)

                messages.error(
                    request,
                    "Unable to update employee."
                )

        else:

            messages.error(
                request,
                "Please correct the employee details."
            )

    else:

        form = EmployeeForm(
            instance=profile,
            user=profile.user
        )

    return render(
        request,
        "accounts/employee_form.html",
        {
            "form": form,
            "title": "Edit Employee",
            "employee": profile,
        }
    )


# ==========================================================
# ACTIVATE / DEACTIVATE EMPLOYEE
# ==========================================================

@superuser_required
@require_POST
def employee_toggle_status(request, pk):

    profile = get_object_or_404(
        EmployeeProfile,
        pk=pk,
        user__is_superuser=False
    )

    profile.user.is_active = not profile.user.is_active

    profile.user.save(update_fields=["is_active"])

    messages.success(
        request,
        "Employee account status updated."
    )

    return redirect("accounts:employee_list")