
from django import forms

from .models import (
    Company,
    ServiceCategory,
    Service,
    ServiceSection,
    ServiceSectionItem,
)


class StyledModelForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = (
                field.widget.attrs.get("class", "") + " form-control"
            ).strip()

            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.setdefault("rows", 4)


class CompanyForm(StyledModelForm):

    class Meta:
        model = Company
        fields = [
            "name",
            "slug",
            "logo",
            "description",
            "is_active",
        ]


class ServiceCategoryForm(StyledModelForm):

    class Meta:
        model = ServiceCategory
        fields = [
            "company",
            "title",
            "slug",
            "description",
            "image",
            "display_order",
            "is_active",
        ]


class ServiceForm(StyledModelForm):

    class Meta:
        model = Service
        fields = [
            "company",
            "category",
            "parent_service",
            "title",
            "slug",
            "short_description",
            "description",
            "image",
            "icon",
            "display_order",
            "is_featured",
            "is_active",
            "seo_title",
            "seo_description",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["category"].queryset = (
            ServiceCategory.objects.select_related("company").all()
        )

        self.fields["parent_service"].queryset = (
            Service.objects.select_related("company", "category").all()
        )

    def clean(self):
        cleaned_data = super().clean()

        company = cleaned_data.get("company")
        category = cleaned_data.get("category")
        parent = cleaned_data.get("parent_service")

        if company and category and category.company_id != company.id:
            self.add_error(
                "category",
                "Choose a category from the selected company.",
            )

        if parent and company and parent.company_id != company.id:
            self.add_error(
                "parent_service",
                "Parent service must belong to the selected company.",
            )

        if parent and category and parent.category_id != category.id:
            self.add_error(
                "parent_service",
                "Parent service must belong to the selected category.",
            )

        if parent and self.instance.pk == parent.pk:
            self.add_error(
                "parent_service",
                "A service cannot be its own parent.",
            )

        return cleaned_data


class ServiceSectionForm(StyledModelForm):

    class Meta:
        model = ServiceSection
        fields = [
            "service",
            "section_type",
            "heading",
            "subheading",
            "content",
            "image",
            "layout_style",
            "display_order",
            "is_active",
        ]


class ServiceSectionItemForm(StyledModelForm):

    class Meta:
        model = ServiceSectionItem
        fields = [
            "section",
            "title",
            "description",
            "image",
            "icon",
            "display_order",
            "is_active",
        ]

from django import forms

from .models import (
    Project,
    ProjectSection,
    ProjectSectionItem,
    ProjectGalleryImage,
    ProjectEnquiry,
)


class ProjectForm(forms.ModelForm):

    class Meta:
        model = Project
        fields = [
            "company",
            "title",
            "slug",
            "short_description",
            "description",
            "featured_image",
            "client_name",
            "location",
            "project_year",
            "is_featured",
            "is_published",
            "display_order",
            "seo_title",
            "seo_description",
        ]

        widgets = {
            "short_description": forms.Textarea(attrs={"rows": 3}),
            "description": forms.Textarea(attrs={"rows": 6}),
            "seo_description": forms.Textarea(attrs={"rows": 3}),
        }


class ProjectSectionForm(forms.ModelForm):

    class Meta:
        model = ProjectSection
        fields = [
            "project",
            "section_type",
            "heading",
            "subheading",
            "content",
            "image",
            "layout_style",
            "display_order",
            "is_active",
        ]

        widgets = {
            "content": forms.Textarea(attrs={"rows": 6}),
        }


class ProjectSectionItemForm(forms.ModelForm):

    class Meta:
        model = ProjectSectionItem
        fields = [
            "section",
            "title",
            "description",
            "image",
            "icon",
            "display_order",
            "is_active",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }


class ProjectGalleryImageForm(forms.ModelForm):

    class Meta:
        model = ProjectGalleryImage
        fields = [
            "project",
            "image",
            "caption",
            "display_order",
            "is_active",
        ]


class ProjectEnquiryForm(forms.ModelForm):

    class Meta:
        model = ProjectEnquiry
        fields = [
            "name",
            "email",
            "phone",
            "subject",
            "message",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Your name"
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Your email address"
            }),
            "phone": forms.TextInput(attrs={
                "placeholder": "Your phone number"
            }),
            "subject": forms.TextInput(attrs={
                "placeholder": "Subject"
            }),
            "message": forms.Textarea(attrs={
                "placeholder": "Tell us about your enquiry",
                "rows": 5
            }),
        }


from django import forms

from .models import (
    Project,
    ProjectSection,
    ProjectSectionItem,
    ProjectGalleryImage,
)


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "company",
            "title",
            "short_description",
            "description",
            "featured_image",
            "client_name",
            "location",
            "project_year",
            "is_featured",
            "is_published",
            "display_order",
            "seo_title",
            "seo_description",
        ]

        widgets = {
            "short_description": forms.Textarea(attrs={"rows": 2}),
            "description": forms.Textarea(attrs={"rows": 5}),
            "seo_description": forms.Textarea(attrs={"rows": 3}),
        }


class ProjectSectionForm(forms.ModelForm):
    class Meta:
        model = ProjectSection
        fields = [
            "project",
            "section_type",
            "heading",
            "subheading",
            "content",
            "image",
            "layout_style",
            "display_order",
            "is_active",
        ]

        widgets = {
            "content": forms.Textarea(attrs={"rows": 5}),
        }


class ProjectSectionItemForm(forms.ModelForm):
    class Meta:
        model = ProjectSectionItem
        fields = [
            "section",
            "title",
            "description",
            "image",
            "icon",
            "display_order",
            "is_active",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }


class ProjectGalleryImageForm(forms.ModelForm):
    class Meta:
        model = ProjectGalleryImage
        fields = [
            "project",
            "image",
            "caption",
            "display_order",
            "is_active",
        ]

from django import forms
from .models import Industry


class IndustryForm(forms.ModelForm):

    class Meta:
        model = Industry

        fields = [
            "name",
            "short_description",
            "description",
            "image",
            "icon",
            "display_order",
            "is_active",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Example: Healthcare"
            }),

            "short_description": forms.TextInput(attrs={
                "placeholder": "Short introduction to this industry"
            }),

            "description": forms.Textarea(attrs={
                "rows": 5,
                "placeholder": "Describe your industry expertise..."
            }),

            "icon": forms.TextInput(attrs={
                "placeholder": "Example: fas fa-heartbeat"
            }),

            "display_order": forms.NumberInput(attrs={
                "min": 0
            }),
        }


from django import forms
from captcha.fields import CaptchaField
from .models import JobPosting, JobApplication, Company


class JobPostingForm(forms.ModelForm):
    class Meta:
        model = JobPosting
        fields = [
            "company",
            "title",
            "location",
            "job_type",
            "experience_level",
            "salary_range",
            "vacancies",
            "description",
            "responsibilities",
            "requirements",
            "skills",
            "application_deadline",
            "is_published",
            "is_active",
        ]

        widgets = {
            "application_deadline": forms.DateInput(
                attrs={"type": "date"}
            ),
            "description": forms.Textarea(attrs={"rows": 5}),
            "responsibilities": forms.Textarea(attrs={"rows": 4}),
            "requirements": forms.Textarea(attrs={"rows": 4}),
            "skills": forms.TextInput(
                attrs={"placeholder": "Python, Django, SQL"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["company"].queryset = Company.objects.filter(
            is_active=True
        )


class JobApplicationForm(forms.ModelForm):
    captcha = CaptchaField()

    class Meta:
        model = JobApplication
        fields = [
            "full_name",
            "email",
            "phone",
            "current_location",
            "experience",
            "resume",
            "cover_letter",
        ]

        widgets = {
            "cover_letter": forms.Textarea(attrs={"rows": 5}),
        }

    def clean_resume(self):
        resume = self.cleaned_data["resume"]

        allowed_extensions = [".pdf", ".doc", ".docx"]
        import os

        extension = os.path.splitext(resume.name)[1].lower()

        if extension not in allowed_extensions:
            raise forms.ValidationError(
                "Upload your resume in PDF, DOC or DOCX format."
            )

        if resume.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "Resume file size must not exceed 5 MB."
            )

        return resume


class ApplicationOTPForm(forms.Form):
    otp = forms.CharField(
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter 6-digit email OTP",
            "inputmode": "numeric",
            "autocomplete": "one-time-code",
        })
    )

    def clean_otp(self):
        otp = self.cleaned_data["otp"]

        if not otp.isdigit():
            raise forms.ValidationError("Enter a valid 6-digit OTP.")

        return otp


class ApplicationModerationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ["status", "admin_notes"]
        widgets = {
            "admin_notes": forms.Textarea(attrs={"rows": 5}),
        }


from django import forms
from captcha.fields import CaptchaField

from .models import ContactInquiry


class ContactForm(forms.ModelForm):
    captcha = CaptchaField(
        label="Security Verification",
        error_messages={
            "invalid": "Incorrect CAPTCHA. Please try again."
        }
    )

    class Meta:
        model = ContactInquiry
        fields = [
            "name",
            "email",
            "phone",
            "subject",
            "message",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Enter your full name",
                "autocomplete": "name",
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Enter your email address",
                "autocomplete": "email",
            }),
            "phone": forms.TextInput(attrs={
                "placeholder": "Enter your phone number",
                "autocomplete": "tel",
            }),
            "subject": forms.TextInput(attrs={
                "placeholder": "What is your enquiry about?",
            }),
            "message": forms.Textarea(attrs={
                "placeholder": "Write your message here...",
                "rows": 5,
            }),
        }


class ContactOTPVerifyForm(forms.Form):
    otp = forms.CharField(
        label="Email Verification Code",
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter 6-digit OTP",
            "maxlength": "6",
            "inputmode": "numeric",
            "autocomplete": "one-time-code",
            "pattern": "[0-9]{6}",
        })
    )

from django import forms
from .models import Client, Testimonial


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = [
            "company",
            "name",
            "logo",
            "website",
            "display_order",
            "is_active",
        ]

        widgets = {
            "company": forms.Select(attrs={"class": "admin-form-control"}),
            "name": forms.TextInput(attrs={
                "class": "admin-form-control",
                "placeholder": "Client name",
            }),
            "logo": forms.ClearableFileInput(attrs={
                "class": "admin-form-control",
                "accept": "image/*",
            }),
            "website": forms.URLInput(attrs={
                "class": "admin-form-control",
                "placeholder": "https://example.com",
            }),
            "display_order": forms.NumberInput(attrs={
                "class": "admin-form-control",
                "min": 0,
            }),
        }


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = [
            "company",
            "client_name",
            "designation",
            "organization",
            "client_photo",
            "message",
            "rating",
            "is_featured",
            "display_order",
            "is_active",
        ]

        widgets = {
            "company": forms.Select(attrs={"class": "admin-form-control"}),
            "client_name": forms.TextInput(attrs={
                "class": "admin-form-control",
                "placeholder": "Client name",
            }),
            "designation": forms.TextInput(attrs={
                "class": "admin-form-control",
                "placeholder": "Designation",
            }),
            "organization": forms.TextInput(attrs={
                "class": "admin-form-control",
                "placeholder": "Organization",
            }),
            "client_photo": forms.ClearableFileInput(attrs={
                "class": "admin-form-control",
                "accept": "image/*",
            }),
            "message": forms.Textarea(attrs={
                "class": "admin-form-control",
                "rows": 5,
                "placeholder": "Write the testimonial...",
            }),
            "rating": forms.Select(attrs={"class": "admin-form-control"}),
            "display_order": forms.NumberInput(attrs={
                "class": "admin-form-control",
                "min": 0,
            }),
        }

from django import forms
from .models import Blog


class BlogForm(forms.ModelForm):

    class Meta:
        model = Blog
        fields = [
            'title',
            'category',
            'short_description',
            'content',
            'featured_image',
            'status',
            'is_featured',
            'seo_title',
            'meta_description',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter blog title'
            }),

            'category': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category'
            }),

            'short_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Write a short description'
            }),

            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 12,
                'placeholder': 'Write your blog content here...'
            }),

            'featured_image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'status': forms.Select(attrs={
                'class': 'form-control'
            }),

            'seo_title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'SEO title'
            }),

            'meta_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'SEO meta description'
            }),
        }

        labels = {
            'is_featured': 'Show as featured blog',
        }