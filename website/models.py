
from django.db import models
from django.utils.text import slugify


def unique_slug(instance, value, queryset):
    base_slug = slugify(value) or "item"
    slug = base_slug
    counter = 1

    while queryset.filter(slug=slug).exclude(pk=instance.pk).exists():
        counter += 1
        slug = f"{base_slug}-{counter}"

    return slug


class Company(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    logo = models.ImageField(upload_to="companies/logos/", blank=True, null=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Companies"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(
                self, self.name, Company.objects.all()
            )
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ServiceCategory(models.Model):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="categories",
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(
        upload_to="services/categories/",
        blank=True,
        null=True,
    )
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "title"]
        constraints = [
            models.UniqueConstraint(
                fields=["company", "slug"],
                name="unique_category_slug_per_company",
            )
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(
                self,
                self.title,
                ServiceCategory.objects.filter(company=self.company),
            )
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.company.name} - {self.title}"


class Service(models.Model):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="services",
    )
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.CASCADE,
        related_name="services",
    )
    parent_service = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name="children",
    )

    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, blank=True)
    short_description = models.TextField(blank=True)
    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="services/",
        blank=True,
        null=True,
    )
    icon = models.CharField(max_length=100, blank=True)

    display_order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    seo_title = models.CharField(max_length=250, blank=True)
    seo_description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "title"]
        constraints = [
            models.UniqueConstraint(
                fields=["company", "slug"],
                name="unique_service_slug_per_company",
            )
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(
                self,
                self.title,
                Service.objects.filter(company=self.company),
            )
        super().save(*args, **kwargs)

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.category_id and self.company_id:
            if self.category.company_id != self.company_id:
                raise ValidationError(
                    {"category": "Category must belong to the selected company."}
                )

        if self.parent_service_id:
            if self.parent_service.company_id != self.company_id:
                raise ValidationError(
                    {"parent_service": "Parent service must belong to the same company."}
                )

            if self.parent_service.category_id != self.category_id:
                raise ValidationError(
                    {"parent_service": "Parent service must belong to the same category."}
                )

            if self.pk and self.parent_service_id == self.pk:
                raise ValidationError(
                    {"parent_service": "A service cannot be its own parent."}
                )

    def __str__(self):
        return self.title


class ServiceSection(models.Model):

    SECTION_TYPES = [
        ("hero", "Hero"),
        ("intro", "Introduction"),
        ("image_text", "Image and Text"),
        ("cards", "Cards"),
        ("features", "Features"),
        ("benefits", "Benefits"),
        ("process", "Process"),
        ("why_choose", "Why Choose Us"),
        ("industries", "Industries"),
        ("testimonials", "Testimonials"),
        ("cta", "Call to Action"),
    ]

    LAYOUT_STYLES = [
        ("full", "Full Width"),
        ("left", "Image Left"),
        ("right", "Image Right"),
        ("grid", "Grid"),
        ("list", "List"),
    ]

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="sections",
    )

    section_type = models.CharField(
        max_length=30,
        choices=SECTION_TYPES,
        default="intro",
    )

    heading = models.CharField(max_length=250, blank=True)
    subheading = models.CharField(max_length=300, blank=True)
    content = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="services/sections/",
        blank=True,
        null=True,
    )

    layout_style = models.CharField(
        max_length=20,
        choices=LAYOUT_STYLES,
        default="full",
    )

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.heading or f"{self.service.title} section"


class ServiceSectionItem(models.Model):

    section = models.ForeignKey(
        ServiceSection,
        on_delete=models.CASCADE,
        related_name="items",
    )

    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="services/section-items/",
        blank=True,
        null=True,
    )

    icon = models.CharField(max_length=100, blank=True)

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title


from django.db import models
from django.utils.text import slugify


class Project(models.Model):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="projects"
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, blank=True)

    short_description = models.TextField(blank=True)
    description = models.TextField(blank=True)

    featured_image = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True
    )

    client_name = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=200, blank=True)
    project_year = models.CharField(max_length=20, blank=True)

    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    seo_title = models.CharField(max_length=255, blank=True)
    seo_description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["company", "slug"],
                name="unique_project_slug_per_company"
            )
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or "project"
            candidate = base_slug
            counter = 1

            while Project.objects.filter(
                company=self.company,
                slug=candidate
            ).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{counter}"
                counter += 1

            self.slug = candidate

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.company.name} - {self.title}"


class ProjectSection(models.Model):

    SECTION_TYPES = [
        ("text", "Text Content"),
        ("image_text", "Image + Text"),
        ("features", "Features"),
        ("gallery", "Image Gallery"),
        ("highlights", "Project Highlights"),
        ("amenities", "Amenities"),
        ("stats", "Statistics"),
        ("cards", "Content Cards"),
    ]

    LAYOUT_CHOICES = [
        ("default", "Default"),
        ("image_left", "Image Left"),
        ("image_right", "Image Right"),
        ("grid", "Grid Layout"),
        ("full", "Full Width"),
    ]

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="sections"
    )

    section_type = models.CharField(
        max_length=30,
        choices=SECTION_TYPES,
        default="text"
    )

    heading = models.CharField(max_length=255, blank=True)
    subheading = models.CharField(max_length=255, blank=True)
    content = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="projects/sections/",
        blank=True,
        null=True
    )

    layout_style = models.CharField(
        max_length=30,
        choices=LAYOUT_CHOICES,
        default="default"
    )

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.heading or f"{self.project.title} section"


class ProjectSectionItem(models.Model):

    section = models.ForeignKey(
        ProjectSection,
        on_delete=models.CASCADE,
        related_name="items"
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="projects/section_items/",
        blank=True,
        null=True
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional icon name or symbol."
    )

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title


class ProjectGalleryImage(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="gallery"
    )

    image = models.ImageField(
        upload_to="projects/gallery/"
    )

    caption = models.CharField(
        max_length=255,
        blank=True
    )

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.caption or self.project.title


class ProjectEnquiry(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="enquiries"
    )

    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.project.title}"

from django.db import models
from django.utils.text import slugify


class Industry(models.Model):

    name = models.CharField(max_length=150, unique=True)

    slug = models.SlugField(
        max_length=170,
        unique=True,
        blank=True
    )

    short_description = models.CharField(
        max_length=300,
        blank=True
    )

    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="industries/",
        blank=True,
        null=True
    )

    icon = models.CharField(
        max_length=80,
        blank=True,
        help_text="Example: fas fa-heartbeat"
    )

    display_order = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name_plural = "Industries"

    def save(self, *args, **kwargs):

        if not self.slug:
            base_slug = slugify(self.name) or "industry"
            candidate = base_slug
            counter = 1

            while Industry.objects.filter(
                slug=candidate
            ).exclude(pk=self.pk).exists():

                counter += 1
                candidate = f"{base_slug}-{counter}"

            self.slug = candidate

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


from django.conf import settings
from django.db import models
from django.utils import timezone


class JobPosting(models.Model):
    JOB_TYPES = [
        ("FULL_TIME", "Full Time"),
        ("PART_TIME", "Part Time"),
        ("CONTRACT", "Contract"),
        ("INTERNSHIP", "Internship"),
        ("REMOTE", "Remote"),
    ]

    EXPERIENCE_LEVELS = [
        ("FRESHER", "Fresher"),
        ("0-2", "0–2 Years"),
        ("2-4", "2–4 Years"),
        ("4-6", "4–6 Years"),
        ("6+", "6+ Years"),
    ]

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="job_postings"
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, blank=True)
    location = models.CharField(max_length=200)
    job_type = models.CharField(max_length=20, choices=JOB_TYPES)
    experience_level = models.CharField(
        max_length=20,
        choices=EXPERIENCE_LEVELS,
        default="FRESHER"
    )
    salary_range = models.CharField(max_length=100, blank=True)
    vacancies = models.PositiveIntegerField(default=1)
    description = models.TextField()
    responsibilities = models.TextField(blank=True)
    requirements = models.TextField(blank=True)
    skills = models.CharField(
        max_length=500,
        blank=True,
        help_text="Separate skills using commas."
    )
    application_deadline = models.DateField(blank=True, null=True)

    is_published = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_job_postings"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["company", "slug"],
                name="unique_job_slug_per_company"
            )
        ]

    def save(self, *args, **kwargs):
        from django.utils.text import slugify

        if not self.slug:
            base_slug = slugify(self.title) or "job"
            candidate = base_slug
            counter = 1

            while JobPosting.objects.filter(
                company=self.company,
                slug=candidate
            ).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{counter}"
                counter += 1

            self.slug = candidate

        super().save(*args, **kwargs)

    @property
    def is_open(self):
        if not self.is_active or not self.is_published:
            return False

        if self.application_deadline and self.application_deadline < timezone.localdate():
            return False

        return True

    def __str__(self):
        return f"{self.title} - {self.company.name}"


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("UNDER_REVIEW", "Under Review"),
        ("SHORTLISTED", "Shortlisted"),
        ("REJECTED", "Rejected"),
        ("HIRED", "Hired"),
    ]

    job = models.ForeignKey(
        JobPosting,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=25)
    current_location = models.CharField(max_length=200, blank=True)
    experience = models.CharField(max_length=100, blank=True)
    resume = models.FileField(upload_to="careers/resumes/")
    cover_letter = models.TextField(blank=True)

    email_verified = models.BooleanField(default=False)
    is_submitted = models.BooleanField(default=False)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )
    admin_notes = models.TextField(blank=True)

    otp_hash = models.CharField(max_length=256, blank=True)
    otp_expires_at = models.DateTimeField(null=True, blank=True)
    otp_attempts = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.job.title}"


from django.db import models


class ContactInquiry(models.Model):
    STATUS_CHOICES = [
        ("new", "New"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
        ("closed", "Closed"),
    ]

    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    email_verified = models.BooleanField(default=False)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )

    admin_notes = models.TextField(blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Inquiry"
        verbose_name_plural = "Contact Inquiries"

    def __str__(self):
        return f"{self.name} - {self.subject}"


class ContactOTP(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    # Store a hash, not the plain OTP.
    otp_hash = models.CharField(max_length=256)

    expires_at = models.DateTimeField()
    last_sent_at = models.DateTimeField()
    attempts = models.PositiveSmallIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"OTP for {self.email}"

from django.db import models


class Client(models.Model):

    class Company(models.TextChoices):
        ETERNAL_GROUP = "eternal_group", "Eternal Group"
        ETERNAL_DIGI = "eternal_digi", "Eternal Digi"
        ETERNAL_INFRA = "eternal_infra", "Eternal Homes Infra & Realty"
        ETERNALPACE = "eternalpace", "Eternalpace Technologies"

    company = models.CharField(
        max_length=30,
        choices=Company.choices,
        db_index=True
    )

    name = models.CharField(max_length=200)

    logo = models.ImageField(
        upload_to="clients/logos/"
    )

    website = models.URLField(
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Client"
        verbose_name_plural = "Clients"

    def __str__(self):
        return f"{self.name} - {self.get_company_display()}"


class Testimonial(models.Model):

    class Company(models.TextChoices):
        ETERNAL_GROUP = "eternal_group", "Eternal Group"
        ETERNAL_DIGI = "eternal_digi", "Eternal Digi"
        ETERNAL_INFRA = "eternal_infra", "Eternal Homes Infra & Realty"
        ETERNALPACE = "eternalpace", "Eternalpace Technologies"

    company = models.CharField(
        max_length=30,
        choices=Company.choices,
        db_index=True
    )

    client_name = models.CharField(max_length=150)

    designation = models.CharField(
        max_length=150,
        blank=True
    )

    organization = models.CharField(
        max_length=200,
        blank=True
    )

    client_photo = models.ImageField(
        upload_to="testimonials/",
        blank=True,
        null=True
    )

    message = models.TextField()

    rating = models.PositiveSmallIntegerField(
        default=5,
        choices=[
            (1, "1 Star"),
            (2, "2 Stars"),
            (3, "3 Stars"),
            (4, "4 Stars"),
            (5, "5 Stars"),
        ]
    )

    is_featured = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"

    def __str__(self):
        return f"{self.client_name} - {self.get_company_display()}"

from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User


class Blog(models.Model):

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=270, unique=True, blank=True)

    category = models.CharField(max_length=100)
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    short_description = models.CharField(max_length=350)
    content = models.TextField()

    featured_image = models.ImageField(
        upload_to='blogs/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )

    is_featured = models.BooleanField(default=False)

    seo_title = models.CharField(max_length=250, blank=True)
    meta_description = models.CharField(max_length=300, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Blog'
        verbose_name_plural = 'Blogs'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1

            while Blog.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title