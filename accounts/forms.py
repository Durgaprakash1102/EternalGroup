from django import forms
from django.conf import settings
from django.contrib.auth import authenticate
from django.contrib.auth.forms import (
    AuthenticationForm,
    SetPasswordForm,
)
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

from captcha.fields import CaptchaField

from .models import EmployeeProfile


# =====================================================
# SUPERUSER REGISTRATION FORM
# =====================================================

class SuperuserRegisterForm(forms.Form):

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter username",
            "autocomplete": "username",
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter email address",
            "autocomplete": "email",
        })
    )

    first_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter first name",
        })
    )

    last_name = forms.CharField(
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter last name",
        })
    )

    registration_key = forms.CharField(
        label="Superuser Registration Key",
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter registration key",
            "autocomplete": "off",
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Create password",
            "autocomplete": "new-password",
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Confirm password",
            "autocomplete": "new-password",
        })
    )

    captcha = CaptchaField()

    def clean_registration_key(self):

        key = self.cleaned_data["registration_key"]

        expected_key = getattr(
            settings,
            "SUPERUSER_REGISTRATION_KEY",
            ""
        )

        if not expected_key or key != expected_key:
            raise forms.ValidationError(
                "Invalid superuser registration key."
            )

        return key

    def clean_username(self):

        username = self.cleaned_data["username"].strip()

        if User.objects.filter(
            username__iexact=username
        ).exists():

            raise forms.ValidationError(
                "Username already exists."
            )

        return username

    def clean_email(self):

        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(
            email__iexact=email
        ).exists():

            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password:

            if password != confirm_password:

                self.add_error(
                    "confirm_password",
                    "Passwords do not match."
                )

            else:

                try:
                    validate_password(password)

                except forms.ValidationError as error:
                    self.add_error("password", error)

        return cleaned_data


# =====================================================
# LOGIN FORM
# =====================================================

class LoginForm(AuthenticationForm):

    username = forms.CharField(
        label="Username or Email",
        widget=forms.TextInput(attrs={
            "placeholder": "Enter username or email",
            "autocomplete": "username",
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter password",
            "autocomplete": "current-password",
        })
    )

    captcha = CaptchaField()

    def clean(self):

        username_or_email = self.cleaned_data.get(
            "username", ""
        ).strip()

        password = self.cleaned_data.get("password")

        if username_or_email and "@" in username_or_email:

            account = User.objects.filter(
                email__iexact=username_or_email
            ).first()

            username = (
                account.username
                if account
                else username_or_email
            )

        else:
            username = username_or_email

        self.cleaned_data["username"] = username

        if username and password:

            self.user_cache = authenticate(
                self.request,
                username=username,
                password=password
            )

            if self.user_cache is None:

                raise forms.ValidationError(
                    "Invalid username/email or password."
                )

            self.confirm_login_allowed(self.user_cache)

        return self.cleaned_data


# =====================================================
# OTP VERIFICATION FORM
# =====================================================

class OTPForm(forms.Form):

    otp = forms.CharField(
        max_length=6,
        min_length=6,
        label="Verification OTP",
        widget=forms.TextInput(attrs={
            "placeholder": "Enter 6-digit OTP",
            "inputmode": "numeric",
            "autocomplete": "one-time-code",
            "maxlength": "6",
            "pattern": "[0-9]{6}",
        })
    )

    def clean_otp(self):

        otp = self.cleaned_data["otp"].strip()

        if not otp.isdigit():

            raise forms.ValidationError(
                "OTP must contain only numbers."
            )

        return otp


# =====================================================
# FORGOT PASSWORD FORM
# =====================================================

class ForgotPasswordForm(forms.Form):

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter your registered email",
            "autocomplete": "email",
        })
    )

    captcha = CaptchaField()


# =====================================================
# RESET PASSWORD FORM
# =====================================================

class ResetPasswordForm(SetPasswordForm):
    pass


# =====================================================
# EMPLOYEE MANAGEMENT FORM
# =====================================================

class EmployeeForm(forms.ModelForm):

    first_name = forms.CharField(max_length=150)

    last_name = forms.CharField(
        max_length=150,
        required=False
    )

    email = forms.EmailField()

    username = forms.CharField(max_length=150)

    initial_password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter initial password",
        }),
        label="Initial Password"
    )

    confirm_password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={
            "placeholder": "Confirm initial password",
        }),
        label="Confirm Initial Password"
    )

    class Meta:

        model = EmployeeProfile

        fields = [
            "employee_id",
            "phone",
            "designation",
            "department",
        ]

    def __init__(self, *args, user=None, **kwargs):

        self.account_user = user

        super().__init__(*args, **kwargs)

        if user:

            self.fields["username"].initial = user.username
            self.fields["email"].initial = user.email
            self.fields["first_name"].initial = user.first_name
            self.fields["last_name"].initial = user.last_name

            self.fields["initial_password"].help_text = (
                "Leave blank to keep the existing password."
            )

        else:

            self.fields["initial_password"].required = True
            self.fields["confirm_password"].required = True

    def clean_username(self):

        username = self.cleaned_data["username"].strip()

        qs = User.objects.filter(
            username__iexact=username
        )

        if self.account_user:
            qs = qs.exclude(pk=self.account_user.pk)

        if qs.exists():

            raise forms.ValidationError(
                "Username already exists."
            )

        return username

    def clean_email(self):

        email = self.cleaned_data["email"].strip().lower()

        qs = User.objects.filter(
            email__iexact=email
        )

        if self.account_user:
            qs = qs.exclude(pk=self.account_user.pk)

        if qs.exists():

            raise forms.ValidationError(
                "Email already exists."
            )

        return email

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get("initial_password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:

            self.add_error(
                "confirm_password",
                "Passwords do not match."
            )

        if password:

            try:
                validate_password(password, self.account_user)

            except forms.ValidationError as error:
                self.add_error("initial_password", error)

        if not self.account_user and not password:

            self.add_error(
                "initial_password",
                "An initial password is required."
            )

        return cleaned_data

    def save_user(self):

        user = self.account_user or User()

        user.username = self.cleaned_data["username"]
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.is_active = True

        password = self.cleaned_data.get("initial_password")

        if password:
            user.set_password(password)

        user.save()

        return user