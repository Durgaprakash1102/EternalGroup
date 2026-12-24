
from django.urls import path
from . import views

app_name = "main"

urlpatterns = [

    # ==================================================
    # HOME
    # ==================================================

    path(
        "",
        views.home,
        name="home"
    ),

    # ==================================================
    # ABOUT
    # ==================================================

    path(
        "about/",
        views.about_us,
        name="about"
    ),

    path(
        "about/eternal-digi/",
        views.eternal_digi_about,
        name="eternal_digi_about"
    ),

    path(
        "about/eternal-pace-tech/",
        views.eternal_pace_tech_about,
        name="eternal_pace_tech_about"
    ),

    path(
        "about/eternal-infra/",
        views.eternal_infra_about,
        name="eternal_infra_about"
    ),

    # ==================================================
    # SERVICE MANAGEMENT
    # ==================================================

    path(
        "manage-services/",
        views.service_manager,
        name="service_manager"
    ),

    # ==================================================
    # PUBLIC SERVICES
    # ==================================================

    path(
        "services/",
        views.service_index,
        name="service_index"
    ),

    path(
        "services/<slug:company_slug>/",
        views.company_services,
        name="company_services"
    ),

    path(
        "services/<slug:company_slug>/<slug:service_slug>/",
        views.service_detail,
        name="service_detail"
    ),

    # ==================================================
    # PUBLIC PROJECTS
    # ==================================================

    path(
        "projects/",
        views.project_index,
        name="project_index"
    ),

    path(
        "projects/<slug:company_slug>/",
        views.company_projects,
        name="company_projects"
    ),

    path(
        "projects/<slug:company_slug>/<slug:project_slug>/",
        views.project_detail,
        name="project_detail"
    ),

    # ==================================================
    # PROJECT MANAGEMENT
    # ==================================================

    path(
        "project-manager/",
        views.project_manager,
        name="project_manager"
    ),

    # ==================================================
    # INDUSTRIES
    # ==================================================

    path(
        "industries/",
        views.industry_list,
        name="industry_list"
    ),

    path(
        "industry-manager/",
        views.industry_manager,
        name="industry_manager"
    ),
    path("careers/", views.careers, name="careers"),
    path(
        "careers/job/<slug:slug>/",
        views.job_detail,
        name="job_detail"
    ),
    path(
        "careers/job/<slug:slug>/apply/",
        views.apply_job,
        name="apply_job"
    ),
    path(
        "careers/verify-application/",
        views.verify_job_application,
        name="verify_job_application"
    ),

    # Job management
    path(
        "job-manager/",
        views.job_manager,
        name="job_manager"
    ),
    path(
        "job-manager/create/",
        views.job_create,
        name="job_create"
    ),
    path(
    "job-manager/<int:pk>/delete/",
    views.job_delete,
    name="job_delete"
),
    path(
        "job-manager/<int:pk>/edit/",
        views.job_edit,
        name="job_edit"
    ),

    # Candidate moderation
    path(
        "candidate-applications/",
        views.candidate_applications,
        name="candidate_applications"
    ),
    path(
        "candidate-applications/<int:pk>/",
        views.application_review,
        name="application_review"
    ),

path("contact/", views.contact, name="contact"),
path("contact/verify/", views.contact_verify, name="contact_verify"),
path("contact/resend-otp/", views.contact_resend_otp, name="contact_resend_otp"),
path("contact/success/", views.contact_success, name="contact_success"),
path(
    "contact-enquiries/",
    views.contact_enquiries,
    name="contact_enquiries"
),
path(
    "admin/clients-testimonials/",
    views.clients_testimonials_manager,
    name="clients_testimonials_manager"
),
path(
        "admin/project-enquiries/",
        views.project_enquiries_manager,
        name="project_enquiries_manager"
    ),

    path(
        "admin/project-enquiries/<int:pk>/action/",
        views.project_enquiry_action,
        name="project_enquiry_action"
    ),
     path('blogs/', views.blog_list, name='blog_list'),
    path('blogs/<slug:slug>/', views.blog_detail, name='blog_detail'),

    # Admin blog CRUD
    path(
        'dashboard/blogs/',
        views.blog_manage,
        {'action': 'list'},
        name='blog_manage'
    ),

    path(
        'dashboard/blogs/create/',
        views.blog_manage,
        {'action': 'create'},
        name='blog_create'
    ),

    path(
        'dashboard/blogs/edit/<int:pk>/',
        views.blog_manage,
        {'action': 'edit'},
        name='blog_edit'
    ),

    path(
        'dashboard/blogs/delete/<int:pk>/',
        views.blog_manage,
        {'action': 'delete'},
        name='blog_delete'
    ),
    path(
    "about/eternal-engineering-solutions/",
    views.eternal_engineering_solutions,
    name="eternal_engineering_solutions"
),
    path("privacy-policy/", views.privacy_policy, name="privacy_policy"),
    path("terms-and-conditions/", views.terms_conditions, name="terms_conditions"),
    path("cookie-policy/", views.cookie_policy, name="cookie_policy"),
    path("disclaimer/", views.disclaimer, name="disclaimer"),
    path("refund-cancellation-policy/", views.refund_policy, name="refund_policy"),
    path("faqs/", views.faqs, name="faqs"),
    path("sitemap/", views.sitemap_page, name="sitemap"),
]
