from django.contrib import admin

from .models import (
    Project,
    ProjectSection,
    ProjectSectionItem,
    ProjectGalleryImage,
    ProjectEnquiry,
)


class ProjectSectionInline(admin.StackedInline):
    model = ProjectSection
    extra = 0
    show_change_link = True


class ProjectGalleryInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1


class ProjectSectionItemInline(admin.TabularInline):
    model = ProjectSectionItem
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "company",
        "location",
        "is_featured",
        "is_published",
        "display_order",
    )

    list_filter = (
        "company",
        "is_featured",
        "is_published",
    )

    search_fields = (
        "title",
        "company__name",
        "location",
        "client_name",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    inlines = [
        ProjectSectionInline,
        ProjectGalleryInline,
    ]


@admin.register(ProjectSection)
class ProjectSectionAdmin(admin.ModelAdmin):

    list_display = (
        "heading",
        "project",
        "section_type",
        "layout_style",
        "display_order",
        "is_active",
    )

    list_filter = (
        "section_type",
        "layout_style",
        "is_active",
        "project__company",
    )

    search_fields = (
        "heading",
        "project__title",
    )

    inlines = [
        ProjectSectionItemInline,
    ]


@admin.register(ProjectSectionItem)
class ProjectSectionItemAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "section",
        "display_order",
        "is_active",
    )

    list_filter = (
        "is_active",
        "section__project__company",
    )

    search_fields = (
        "title",
        "section__heading",
        "section__project__title",
    )


@admin.register(ProjectGalleryImage)
class ProjectGalleryImageAdmin(admin.ModelAdmin):

    list_display = (
        "project",
        "caption",
        "display_order",
        "is_active",
    )

    list_filter = (
        "is_active",
        "project__company",
    )

    search_fields = (
        "caption",
        "project__title",
    )


@admin.register(ProjectEnquiry)
class ProjectEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "phone",
        "project",
        "is_read",
        "created_at",
    )

    list_filter = (
        "is_read",
        "project__company",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "phone",
        "project__title",
    )

    readonly_fields = (
        "created_at",
    )


from django.contrib import admin
from .models import ContactInquiry, ContactOTP


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "phone",
        "subject",
        "status",
        "email_verified",
        "created_at",
    )

    list_filter = ("status", "email_verified", "created_at")
    search_fields = ("name", "email", "phone", "subject", "message")
    readonly_fields = ("created_at", "updated_at")
    list_editable = ("status",)
    ordering = ("-created_at",)


@admin.register(ContactOTP)
class ContactOTPAdmin(admin.ModelAdmin):
    list_display = ("email", "expires_at", "attempts", "created_at")
    search_fields = ("email",)
    readonly_fields = (
        "name",
        "email",
        "phone",
        "subject",
        "message",
        "otp_hash",
        "expires_at",
        "last_sent_at",
        "attempts",
        "created_at",
    )


from django.contrib import admin
from .models import Client, Testimonial


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "company",
        "website",
        "is_active",
        "display_order",
    )

    list_filter = (
        "company",
        "is_active",
    )

    search_fields = (
        "name",
    )

    list_editable = (
        "is_active",
        "display_order",
    )

    ordering = (
        "company",
        "display_order",
    )


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):

    list_display = (
        "client_name",
        "organization",
        "company",
        "rating",
        "is_featured",
        "is_active",
        "display_order",
    )

    list_filter = (
        "company",
        "rating",
        "is_featured",
        "is_active",
    )

    search_fields = (
        "client_name",
        "organization",
        "message",
    )

    list_editable = (
        "is_featured",
        "is_active",
        "display_order",
    )

    ordering = (
        "company",
        "display_order",
    )