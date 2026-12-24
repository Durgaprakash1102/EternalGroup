from django.shortcuts import render
from .utils import notify_superusers
from functools import wraps
from django.contrib.auth.decorators import login_required


def employee_access_required(view_func):
    """
    Allow any authenticated user to access the view.
    Superuser status is not required.
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        return view_func(request, *args, **kwargs)

    return wrapper

def home(request):
    return render(request, 'home.html')

def about_us(request):
    return render(request, "about.html")

def eternal_digi_about(request):
    return render(request, 'about/eternal_digi.html')

def eternal_pace_tech_about(request):
    return render(request, 'about/eternal_pace_tech.html')

def eternal_infra_about(request):
    return render(request, 'about/eternal_infra.html')


from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q, Prefetch
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import (
    Company,
    ServiceCategory,
    Service,
    ServiceSection,
    ServiceSectionItem,
)

from .forms import (
    CompanyForm,
    ServiceCategoryForm,
    ServiceForm,
    ServiceSectionForm,
    ServiceSectionItemForm,
)


MANAGEMENT_CONFIG = {
    "company": {
        "model": Company,
        "form": CompanyForm,
        "title": "Company",
    },
    "category": {
        "model": ServiceCategory,
        "form": ServiceCategoryForm,
        "title": "Category",
    },
    "service": {
        "model": Service,
        "form": ServiceForm,
        "title": "Service",
    },
    "section": {
        "model": ServiceSection,
        "form": ServiceSectionForm,
        "title": "Section",
    },
    "item": {
        "model": ServiceSectionItem,
        "form": ServiceSectionItemForm,
        "title": "Section item",
    },
}


def apply_form_dropdowns(form, company_id=None):
    """
    Restrict relationship dropdowns by company and give options
    searchable, company-aware labels.
    """

    fields = form.fields

    company_field = fields.get("company")
    category_field = fields.get("category")
    service_field = fields.get("service")
    parent_field = fields.get("parent_service")
    section_field = fields.get("section")

    # Company dropdown
    if company_field:
        company_field.queryset = Company.objects.all().order_by("name")

    # Category dropdown
    if category_field:
        categories = ServiceCategory.objects.select_related(
            "company"
        ).all()

        if company_id:
            categories = categories.filter(company_id=company_id)

        category_field.queryset = categories.order_by(
            "company__name", "display_order", "title"
        )

        category_field.label_from_instance = (
            lambda obj: f"{obj.company.name} — {obj.title}"
        )

    # Service dropdown
    if service_field:
        service_queryset = Service.objects.select_related(
            "company", "category"
        ).all()

        if company_id:
            service_queryset = service_queryset.filter(
                company_id=company_id
            )

        service_field.queryset = service_queryset.order_by(
            "company__name", "category__title", "title"
        )

        service_field.label_from_instance = (
            lambda obj: (
                f"{obj.company.name} — "
                f"{obj.category.title} — "
                f"{obj.title}"
            )
        )

    # Parent service dropdown
    if parent_field:
        parent_queryset = Service.objects.select_related(
            "company", "category"
        ).all()

        if company_id:
            parent_queryset = parent_queryset.filter(
                company_id=company_id
            )

        parent_field.queryset = parent_queryset.order_by(
            "company__name", "title"
        )

        parent_field.label_from_instance = (
            lambda obj: f"{obj.company.name} — {obj.title}"
        )

    # Section dropdown for section items
    if section_field:
        section_queryset = ServiceSection.objects.select_related(
            "service",
            "service__company",
        ).all()

        if company_id:
            section_queryset = section_queryset.filter(
                service__company_id=company_id
            )

        section_field.queryset = section_queryset.order_by(
            "service__company__name",
            "service__title",
            "display_order",
        )

        section_field.label_from_instance = (
            lambda obj: (
                f"{obj.service.company.name} — "
                f"{obj.service.title} — "
                f"{obj.heading or 'Untitled section'}"
            )
        )


def create_manager_form(form_class, data=None, files=None,
                        instance=None, company_id=None):
    form = form_class(
        data=data,
        files=files,
        instance=instance,
    )
    apply_form_dropdowns(form, company_id)
    return form


def filter_manager_records(tab, queryset, search, company_id):
    """
    Apply company and text search filters to each management tab.
    """

    if tab == "company":
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search)
                | Q(slug__icontains=search)
                | Q(description__icontains=search)
            )

    elif tab == "category":
        if company_id:
            queryset = queryset.filter(company_id=company_id)

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search)
                | Q(slug__icontains=search)
                | Q(description__icontains=search)
                | Q(company__name__icontains=search)
            )

    elif tab == "service":
        if company_id:
            queryset = queryset.filter(company_id=company_id)

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search)
                | Q(slug__icontains=search)
                | Q(short_description__icontains=search)
                | Q(description__icontains=search)
                | Q(company__name__icontains=search)
                | Q(category__title__icontains=search)
                | Q(parent_service__title__icontains=search)
            )

    elif tab == "section":
        if company_id:
            queryset = queryset.filter(
                service__company_id=company_id
            )

        if search:
            queryset = queryset.filter(
                Q(heading__icontains=search)
                | Q(subheading__icontains=search)
                | Q(content__icontains=search)
                | Q(service__title__icontains=search)
                | Q(service__company__name__icontains=search)
            )

    elif tab == "item":
        if company_id:
            queryset = queryset.filter(
                section__service__company_id=company_id
            )

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search)
                | Q(description__icontains=search)
                | Q(section__heading__icontains=search)
                | Q(section__service__title__icontains=search)
                | Q(section__service__company__name__icontains=search)
            )

    return queryset


def manager_context(forms, active_tab, search="", company_id="",
                    edit_object=None):

    companies = Company.objects.all().order_by("name")

    categories = ServiceCategory.objects.select_related(
        "company"
    ).all().order_by("company__name", "display_order", "title")

    services = Service.objects.select_related(
        "company", "category", "parent_service"
    ).all().order_by("company__name", "display_order", "title")

    sections = ServiceSection.objects.select_related(
        "service", "service__company"
    ).all().order_by(
        "service__company__name",
        "service__title",
        "display_order",
    )

    items = ServiceSectionItem.objects.select_related(
        "section",
        "section__service",
        "section__service__company",
    ).all().order_by(
        "section__service__company__name",
        "section__service__title",
        "display_order",
    )

    # Apply company and search filters to the active listing.
    companies = filter_manager_records(
        "company", companies, search, company_id
    )
    categories = filter_manager_records(
        "category", categories, search, company_id
    )
    services = filter_manager_records(
        "service", services, search, company_id
    )
    sections = filter_manager_records(
        "section", sections, search, company_id
    )
    items = filter_manager_records(
        "item", items, search, company_id
    )

    return {
        "forms": forms,
        "active_tab": active_tab,
        "edit_object": edit_object,

        "companies": companies,
        "categories": categories,
        "services": services,
        "sections": sections,
        "items": items,

        "all_companies": Company.objects.all().order_by("name"),
        "selected_company": company_id,
        "search_query": search,

        # Unfiltered dashboard totals
        "company_count": Company.objects.count(),
        "category_count": ServiceCategory.objects.count(),
        "service_count": Service.objects.count(),
        "section_count": ServiceSection.objects.count(),
        "item_count": ServiceSectionItem.objects.count(),
    }

@employee_access_required
def service_manager(request):

    active_tab = request.GET.get("tab", "company")

    if active_tab not in MANAGEMENT_CONFIG:
        active_tab = "company"

    search = request.GET.get("q", "").strip()
    company_id = request.GET.get("company", "").strip()

    if not company_id and request.method == "GET":
        company_id = request.GET.get("company_id", "").strip()

    if company_id and not company_id.isdigit():
        company_id = ""

    forms = {
        key: create_manager_form(config["form"], company_id=company_id)
        for key, config in MANAGEMENT_CONFIG.items()
    }

    edit_object = None

    if request.method == "POST":

        form_type = request.POST.get("form_type")
        action = request.POST.get("action", "save")

        config = MANAGEMENT_CONFIG.get(form_type)

        if not config:
            messages.error(request, "Invalid management request.")
            return redirect("main:service_manager")

        active_tab = form_type
        object_id = request.POST.get("object_id")

        instance = None

        if object_id:
            instance = get_object_or_404(
                config["model"],
                pk=object_id,
            )

        if action == "delete":

            if instance:
                instance.delete()
                messages.success(
                    request,
                    f'{config["title"]} deleted successfully.',
                )

            return redirect(
                f'{reverse("main:service_manager")}?tab={form_type}'
            )

        # Resolve selected company for dependent form dropdowns.
        posted_company = request.POST.get("company", "").strip()

        if not posted_company and form_type == "service":
            posted_category = request.POST.get("category")
            if posted_category:
                posted_company = str(
                    ServiceCategory.objects.filter(
                        pk=posted_category
                    ).values_list("company_id", flat=True).first() or ""
                )

        if not posted_company and form_type == "section":
            posted_service = request.POST.get("service")
            if posted_service:
                posted_company = str(
                    Service.objects.filter(
                        pk=posted_service
                    ).values_list("company_id", flat=True).first() or ""
                )

        if not posted_company and form_type == "item":
            posted_section = request.POST.get("section")
            if posted_section:
                posted_company = str(
                    ServiceSection.objects.filter(
                        pk=posted_section
                    ).values_list(
                        "service__company_id", flat=True
                    ).first() or ""
                )

        form = create_manager_form(
            config["form"],
            data=request.POST,
            files=request.FILES,
            instance=instance,
            company_id=posted_company or company_id,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                f'{config["title"]} saved successfully.',
            )

            return redirect(
                f'{reverse("main:service_manager")}?tab={form_type}'
            )

        forms[form_type] = form
        edit_object = instance
        company_id = posted_company or company_id

    else:

        edit_type = request.GET.get("edit_type")
        edit_id = request.GET.get("edit_id")

        if edit_type in MANAGEMENT_CONFIG and edit_id:

            config = MANAGEMENT_CONFIG[edit_type]

            edit_object = get_object_or_404(
                config["model"],
                pk=edit_id,
            )

            if edit_type == "category":
                company_id = str(edit_object.company_id)

            elif edit_type == "service":
                company_id = str(edit_object.company_id)

            elif edit_type == "section":
                company_id = str(edit_object.service.company_id)

            elif edit_type == "item":
                company_id = str(
                    edit_object.section.service.company_id
                )

            forms[edit_type] = create_manager_form(
                config["form"],
                instance=edit_object,
                company_id=company_id,
            )

            active_tab = edit_type

    context = manager_context(
        forms=forms,
        active_tab=active_tab,
        search=search,
        company_id=company_id,
        edit_object=edit_object,
    )

    return render(
        request,
        "website/service_manager.html",
        context,
    )


# ==========================================================
# PUBLIC: ALL SERVICES
# ==========================================================

def service_index(request):

    companies = Company.objects.filter(
        is_active=True,
    ).order_by("name")

    services = Service.objects.filter(
        is_active=True,
        company__is_active=True,
        parent_service__isnull=True,
    ).select_related(
        "company",
        "category",
    ).order_by(
        "display_order",
        "title",
    )

    return render(
        request,
        "website/services/index.html",
        {
            "companies": companies,
            "services": services,
        },
    )


# ==========================================================
# PUBLIC: SERVICES BY COMPANY
# ==========================================================

def company_services(request, company_slug):

    company = get_object_or_404(
        Company,
        slug=company_slug,
        is_active=True,
    )

    categories = ServiceCategory.objects.filter(
        company=company,
        is_active=True,
    ).order_by(
        "display_order",
        "title",
    )

    services = Service.objects.filter(
        company=company,
        is_active=True,
        parent_service__isnull=True,
    ).select_related(
        "category",
    ).prefetch_related(
        "children",
    ).order_by(
        "display_order",
        "title",
    )

    return render(
        request,
        "website/services/company_services.html",
        {
            "company": company,
            "categories": categories,
            "services": services,
        },
    )


# ==========================================================
# PUBLIC: SERVICE DETAIL
# ==========================================================

def service_detail(request, company_slug, service_slug):

    service = get_object_or_404(
        Service.objects.select_related(
            "company",
            "category",
            "parent_service",
        ).prefetch_related(
            Prefetch(
                "sections",
                queryset=ServiceSection.objects.filter(
                    is_active=True
                ).order_by("display_order").prefetch_related(
                    Prefetch(
                        "items",
                        queryset=ServiceSectionItem.objects.filter(
                            is_active=True
                        ).order_by("display_order"),
                    )
                ),
            ),
            "children",
        ),
        company__slug=company_slug,
        company__is_active=True,
        slug=service_slug,
        is_active=True,
    )

    related_services = Service.objects.filter(
        company=service.company,
        category=service.category,
        is_active=True,
        parent_service__isnull=True,
    ).exclude(
        pk=service.pk,
    ).order_by(
        "display_order",
        "title",
    )[:4]

    return render(
        request,
        "website/services/service_detail.html",
        {
            "service": service,
            "sections": service.sections.all(),
            "related_services": related_services,
        },
    )

from django.shortcuts import (
    render,
    get_object_or_404,
    redirect,
)
from django.contrib import messages
from django.db.models import Prefetch

from .models import (
    Project,
    ProjectSection,
    ProjectSectionItem,
    ProjectGalleryImage,
    Company,
)
from .forms import ProjectEnquiryForm


def project_index(request):

    projects = Project.objects.filter(
        is_published=True,
        company__is_active=True
    ).select_related(
        "company"
    ).order_by(
        "display_order",
        "-created_at"
    )

    companies = Company.objects.filter(
        is_active=True,
        projects__is_published=True
    ).distinct()

    selected_company = request.GET.get("company", "").strip()

    if selected_company:
        projects = projects.filter(
            company__slug=selected_company
        )

    featured_projects = projects.filter(is_featured=True)

    context = {
        "projects": projects,
        "featured_projects": featured_projects,
        "companies": companies,
        "selected_company": selected_company,
    }

    return render(
        request,
        "main/projects/project_index.html",
        context
    )


def project_detail(request, company_slug, project_slug):

    active_items = ProjectSectionItem.objects.filter(
        is_active=True
    ).order_by("display_order", "id")

    active_sections = ProjectSection.objects.filter(
        is_active=True
    ).prefetch_related(
        Prefetch(
            "items",
            queryset=active_items
        )
    ).order_by(
        "display_order",
        "id"
    )

    project = get_object_or_404(
        Project.objects.select_related(
            "company"
        ).prefetch_related(
            Prefetch(
                "sections",
                queryset=active_sections
            ),
            Prefetch(
                "gallery",
                queryset=ProjectGalleryImage.objects.filter(
                    is_active=True
                ).order_by("display_order", "id")
            )
        ),
        company__slug=company_slug,
        slug=project_slug,
        company__is_active=True,
        is_published=True,
    )

    enquiry_form = ProjectEnquiryForm()

    if request.method == "POST":

        enquiry_form = ProjectEnquiryForm(request.POST)

        if enquiry_form.is_valid():

            enquiry = enquiry_form.save(commit=False)
            enquiry.project = project
            enquiry.save()

            messages.success(
                request,
                "Thank you! Your enquiry has been submitted successfully."
            )

            return redirect(
                "main:project_detail",
                company_slug=company_slug,
                project_slug=project_slug
            )

        messages.error(
            request,
            "Please correct the errors in the enquiry form."
        )

    related_projects = Project.objects.filter(
        company=project.company,
        is_published=True,
        company__is_active=True
    ).exclude(
        pk=project.pk
    ).order_by(
        "display_order",
        "-created_at"
    )[:3]

    context = {
        "project": project,
        "sections": project.sections.all(),
        "gallery_images": project.gallery.all(),
        "related_projects": related_projects,
        "enquiry_form": enquiry_form,
    }

    return render(
        request,
        "main/projects/project_detail.html",
        context
 

   )

def company_projects(request, company_slug):

    company = get_object_or_404(
        Company,
        slug=company_slug,
        is_active=True
    )

    projects = Project.objects.filter(
        company=company,
        is_published=True
    ).select_related(
        "company"
    ).order_by(
        "display_order",
        "-created_at"
    )

    featured_projects = projects.filter(is_featured=True)

    context = {
        "company": company,
        "projects": projects,
        "featured_projects": featured_projects,
    }

    return render(
        request,
        "main/projects/company_projects.html",
        context
    )


from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import (
    Company,
    Project,
    ProjectSection,
    ProjectSectionItem,
    ProjectGalleryImage,
)

from .forms import (
    ProjectForm,
    ProjectSectionForm,
    ProjectSectionItemForm,
    ProjectGalleryImageForm,
)


PROJECT_MANAGER_CONFIG = {
    "project": {
        "model": Project,
        "form": ProjectForm,
        "title": "Project",
    },
    "section": {
        "model": ProjectSection,
        "form": ProjectSectionForm,
        "title": "Project section",
    },
    "item": {
        "model": ProjectSectionItem,
        "form": ProjectSectionItemForm,
        "title": "Section item",
    },
    "gallery": {
        "model": ProjectGalleryImage,
        "form": ProjectGalleryImageForm,
        "title": "Gallery image",
    },
}


def project_manager_context(forms, active_tab, edit_object=None, request=None):

    companies = Company.objects.all().order_by("name")

    projects = Project.objects.select_related(
        "company"
    ).order_by("company__name", "display_order", "title")

    sections = ProjectSection.objects.select_related(
        "project", "project__company"
    ).order_by("project__title", "display_order")

    items = ProjectSectionItem.objects.select_related(
        "section", "section__project", "section__project__company"
    ).order_by("section__project__title", "display_order")

    gallery = ProjectGalleryImage.objects.select_related(
        "project", "project__company"
    ).order_by("project__title", "display_order")

    search = request.GET.get("search", "").strip() if request else ""
    company_id = request.GET.get("company", "") if request else ""
    project_id = request.GET.get("project", "") if request else ""
    status = request.GET.get("status", "") if request else ""

    if active_tab == "project":
        if search:
            projects = projects.filter(
                Q(title__icontains=search)
                | Q(location__icontains=search)
                | Q(company__name__icontains=search)
            )
        if company_id:
            projects = projects.filter(company_id=company_id)
        if status in ("1", "0"):
            projects = projects.filter(is_published=(status == "1"))

    elif active_tab == "section":
        if search:
            sections = sections.filter(
                Q(heading__icontains=search)
                | Q(project__title__icontains=search)
                | Q(project__company__name__icontains=search)
            )
        if company_id:
            sections = sections.filter(project__company_id=company_id)
        if project_id:
            sections = sections.filter(project_id=project_id)
        if status in ("1", "0"):
            sections = sections.filter(is_active=(status == "1"))

    elif active_tab == "item":
        if search:
            items = items.filter(
                Q(title__icontains=search)
                | Q(section__heading__icontains=search)
                | Q(section__project__title__icontains=search)
            )
        if company_id:
            items = items.filter(
                section__project__company_id=company_id
            )
        if project_id:
            items = items.filter(section__project_id=project_id)
        if status in ("1", "0"):
            items = items.filter(is_active=(status == "1"))

    elif active_tab == "gallery":
        if search:
            gallery = gallery.filter(
                Q(caption__icontains=search)
                | Q(project__title__icontains=search)
                | Q(project__company__name__icontains=search)
            )
        if company_id:
            gallery = gallery.filter(project__company_id=company_id)
        if project_id:
            gallery = gallery.filter(project_id=project_id)
        if status in ("1", "0"):
            gallery = gallery.filter(is_active=(status == "1"))

    return {
        "forms": forms,
        "active_tab": active_tab,
        "edit_object": edit_object,

        "companies": companies,
        "all_projects": Project.objects.select_related(
            "company"
        ).order_by("company__name", "title"),

        "projects": projects,
        "sections": sections,
        "items": items,
        "gallery": gallery,

        "project_count": Project.objects.count(),
        "section_count": ProjectSection.objects.count(),
        "item_count": ProjectSectionItem.objects.count(),
        "gallery_count": ProjectGalleryImage.objects.count(),

        "search": search,
        "company_filter": company_id,
        "project_filter": project_id,
        "status_filter": status,
    }

@employee_access_required
def project_manager(request):

    active_tab = request.GET.get("tab", "project")

    if active_tab not in PROJECT_MANAGER_CONFIG:
        active_tab = "project"

    forms = {
        key: config["form"]()
        for key, config in PROJECT_MANAGER_CONFIG.items()
    }

    edit_object = None

    if request.method == "POST":

        form_type = request.POST.get("form_type")
        action = request.POST.get("action", "save")

        config = PROJECT_MANAGER_CONFIG.get(form_type)

        if not config:
            messages.error(request, "Invalid project management request.")
            return redirect("main:project_manager")

        active_tab = form_type
        object_id = request.POST.get("object_id")
        instance = None

        if object_id:
            instance = get_object_or_404(
                config["model"],
                pk=object_id,
            )

        if action == "delete":

            if instance:
                instance.delete()
                messages.success(
                    request,
                    f'{config["title"]} deleted successfully.',
                )

            return redirect(
                f'{reverse("main:project_manager")}?tab={form_type}'
            )

        form = config["form"](
            request.POST,
            request.FILES,
            instance=instance,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                f'{config["title"]} saved successfully.',
            )

            return redirect(
                f'{reverse("main:project_manager")}?tab={form_type}'
            )

        forms[form_type] = form
        edit_object = instance

    else:

        edit_type = request.GET.get("edit_type")
        edit_id = request.GET.get("edit_id")

        if edit_type in PROJECT_MANAGER_CONFIG and edit_id:

            config = PROJECT_MANAGER_CONFIG[edit_type]

            edit_object = get_object_or_404(
                config["model"],
                pk=edit_id,
            )

            forms[edit_type] = config["form"](
                instance=edit_object
            )

            active_tab = edit_type

    context = project_manager_context(
        forms,
        active_tab,
        edit_object,
        request,
    )

    return render(
        request,
        "website/project_manager.html",
        context,
    )

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)

from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test

from .models import Industry
from .forms import IndustryForm


# ==========================================
# SUPERUSER ACCESS
# ==========================================

def superuser_required(view_func):

    return user_passes_test(
        lambda user: (
            user.is_authenticated and user.is_superuser
        ),
        login_url="admin:login"
    )(view_func)


# ==========================================
# PUBLIC INDUSTRIES PAGE
# ==========================================

def industry_list(request):

    industries = Industry.objects.filter(
        is_active=True
    ).order_by(
        "display_order",
        "name"
    )

    context = {
        "industries": industries,
    }

    return render(
        request,
        "main/industries/industry_list.html",
        context
    )


# ==========================================
# INDUSTRY MANAGER
# SUPERUSER ONLY
# ==========================================

@employee_access_required
def industry_manager(request):

    edit_id = request.GET.get("edit")

    edit_object = None

    if edit_id:
        edit_object = get_object_or_404(
            Industry,
            pk=edit_id
        )

    # --------------------------------------
    # POST REQUEST
    # --------------------------------------

    if request.method == "POST":

        action = request.POST.get("action", "save")

        object_id = request.POST.get("object_id")

        # DELETE INDUSTRY
        if action == "delete":

            industry = get_object_or_404(
                Industry,
                pk=object_id
            )

            industry.delete()

            messages.success(
                request,
                "Industry deleted successfully."
            )

            return redirect("main:industry_manager")

        # ADD / UPDATE INDUSTRY

        instance = None

        if object_id:
            instance = get_object_or_404(
                Industry,
                pk=object_id
            )

        form = IndustryForm(
            request.POST,
            request.FILES,
            instance=instance
        )

        if form.is_valid():

            form.save()

            if instance:
                messages.success(
                    request,
                    "Industry updated successfully."
                )
            else:
                messages.success(
                    request,
                    "Industry added successfully."
                )

            return redirect("main:industry_manager")

        messages.error(
            request,
            "Please correct the errors in the form."
        )

        edit_object = instance

    else:

        form = IndustryForm(
            instance=edit_object
        )

    # --------------------------------------
    # SEARCH
    # --------------------------------------

    search = request.GET.get(
        "search",
        ""
    ).strip()

    industries = Industry.objects.all()

    if search:

        industries = industries.filter(
            name__icontains=search
        )

    # --------------------------------------
    # STATISTICS
    # --------------------------------------

    context = {

        "form": form,

        "edit_object": edit_object,

        "industries": industries,

        "industry_count": Industry.objects.count(),

        "active_count": Industry.objects.filter(
            is_active=True
        ).count(),

        "inactive_count": Industry.objects.filter(
            is_active=False
        ).count(),

        "search": search,
    }

    return render(
        request,
        "main/industries/industry_manager.html",
        context
    )


import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import JobPosting, JobApplication, Company
from .forms import (
    JobPostingForm,
    JobApplicationForm,
    ApplicationOTPForm,
    ApplicationModerationForm,
)


def superuser_only(view_func):
    """
    Backward-compatible decorator.
    Allows any logged-in employee, not only superusers.
    """
    return employee_access_required(view_func)

# ---------------- PUBLIC CAREERS PAGE ----------------

def careers(request):
    jobs = JobPosting.objects.filter(
        is_published=True,
        is_active=True
    ).select_related("company")

    jobs = [
        job for job in jobs if job.is_open
    ]

    companies = Company.objects.filter(
        is_active=True,
        job_postings__is_published=True,
        job_postings__is_active=True
    ).distinct()

    selected_company = request.GET.get("company")
    search = request.GET.get("q", "").strip()

    if selected_company:
        jobs = [
            job for job in jobs
            if str(job.company_id) == selected_company
        ]

    if search:
        jobs = [
            job for job in jobs
            if search.lower() in job.title.lower()
            or search.lower() in job.location.lower()
            or search.lower() in job.company.name.lower()
        ]

    return render(request, "careers/careers.html", {
        "jobs": jobs,
        "companies": companies,
        "selected_company": selected_company,
        "search": search,
    })


def job_detail(request, slug):
    job = get_object_or_404(
        JobPosting.objects.select_related("company"),
        slug=slug,
        is_published=True,
        is_active=True
    )

    if not job.is_open:
        messages.info(request, "Applications for this job are closed.")
        return redirect("main:careers")

    return render(request, "careers/job_detail.html", {
        "job": job
    })


# ---------------- APPLY AND EMAIL OTP ----------------

def apply_job(request, slug):
    job = get_object_or_404(
        JobPosting,
        slug=slug,
        is_published=True,
        is_active=True
    )

    if not job.is_open:
        messages.error(request, "This job is no longer accepting applications.")
        return redirect("main:careers")

    if request.method == "POST":
        form = JobApplicationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.email = application.email.lower().strip()
            application.email_verified = False
            application.is_submitted = False

            otp = f"{secrets.randbelow(1000000):06d}"

            application.otp_hash = make_password(otp)
            application.otp_expires_at = timezone.now() + timedelta(minutes=5)
            application.otp_attempts = 0
            application.save()

            try:
                send_mail(
                    subject="Verify your job application email",
                    message=(
                        f"Hello {application.full_name},\n\n"
                        f"Your verification OTP is: {otp}\n\n"
                        "This OTP expires in 5 minutes. "
                        "Do not share it with anyone."
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[application.email],
                    fail_silently=False,
                )
            except Exception:
                application.delete()
                messages.error(
                    request,
                    "Unable to send verification email. Please try again."
                )
                return redirect("main:apply_job", slug=job.slug)

            request.session["pending_job_application_id"] = application.pk

            messages.success(
                request,
                "OTP sent to your email. Verify your email to submit your application."
            )
            return redirect("main:verify_job_application")

    else:
        form = JobApplicationForm()

    return render(request, "careers/apply_job.html", {
        "job": job,
        "form": form,
    })



def verify_job_application(request):
    application_id = request.session.get(
        "pending_job_application_id"
    )

    if not application_id:
        messages.error(
            request,
            "Please start your job application first."
        )
        return redirect("main:careers")

    application = get_object_or_404(
        JobApplication,
        pk=application_id,
        is_submitted=False
    )

    if request.method == "POST":
        form = ApplicationOTPForm(request.POST)

        if form.is_valid():

            if (
                application.otp_expires_at is None
                or timezone.now() > application.otp_expires_at
            ):
                messages.error(
                    request,
                    "OTP expired. Please apply again."
                )
                return redirect(
                    "main:apply_job",
                    slug=application.job.slug
                )

            if application.otp_attempts >= 5:
                messages.error(
                    request,
                    "Too many incorrect OTP attempts. Please apply again."
                )
                return redirect(
                    "main:apply_job",
                    slug=application.job.slug
                )

            application.otp_attempts += 1
            application.save(update_fields=["otp_attempts"])

            if check_password(
                form.cleaned_data["otp"],
                application.otp_hash
            ):

                application.email_verified = True
                application.is_submitted = True
                application.status = "PENDING"
                application.submitted_at = timezone.now()
                application.otp_hash = ""
                application.otp_expires_at = None

                application.save()

                # Notify all active superusers
                notify_superusers(
                    subject=(
                        f"New Job Application Received - "
                        f"{application.job.title}"
                    ),
                    message=(
                        "A new job application has been successfully submitted.\n\n"

                        "CANDIDATE DETAILS\n"
                        "------------------------------\n"
                        f"Name: {application.full_name}\n"
                        f"Email: {application.email}\n"
                        f"Phone: {application.phone}\n"
                        f"Location: {application.current_location or 'Not provided'}\n"
                        f"Experience: {application.experience or 'Not provided'}\n\n"

                        "JOB DETAILS\n"
                        "------------------------------\n"
                        f"Position: {application.job.title}\n"
                        f"Company: {application.job.company.name}\n"
                        f"Application Date: {application.submitted_at}\n\n"

                        "VERIFICATION DETAILS\n"
                        "------------------------------\n"
                        "Email Verified: Yes\n"
                        "Application Status: Pending\n\n"

                        "Please log in to the Eternal Group Admin Dashboard "
                        "to review this candidate application."
                    )
                )

                request.session.pop(
                    "pending_job_application_id",
                    None
                )

                messages.success(
                    request,
                    "Your application has been submitted successfully!"
                )

                return redirect("main:careers")

            messages.error(
                request,
                "Incorrect OTP. Please try again."
            )

    else:
        form = ApplicationOTPForm()

    return render(
        request,
        "careers/verify_application_otp.html",
        {
            "form": form,
            "application": application,
        }
    )

# ---------------- JOB MANAGEMENT ----------------

@employee_access_required
def job_manager(request):
    jobs = JobPosting.objects.select_related("company").all()

    return render(request, "careers/job_manager.html", {
        "jobs": jobs,
    })


@employee_access_required
def job_create(request):
    if request.method == "POST":
        form = JobPostingForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.created_by = request.user
            job.save()

            messages.success(request, "Job posting created successfully.")
            return redirect("main:job_manager")
    else:
        form = JobPostingForm()

    return render(request, "careers/job_form.html", {
        "form": form,
        "page_title": "Create Job",
    })

@employee_access_required
def job_edit(request, pk):
    job = get_object_or_404(JobPosting, pk=pk)

    if request.method == "POST":
        form = JobPostingForm(request.POST, instance=job)

        if form.is_valid():
            form.save()
            messages.success(request, "Job posting updated.")
            return redirect("main:job_manager")
    else:
        form = JobPostingForm(instance=job)

    return render(request, "careers/job_form.html", {
        "form": form,
        "page_title": "Edit Job",
    })

from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.views.decorators.http import require_POST

from .models import JobPosting


@user_passes_test(lambda user: user.is_superuser)
@require_POST
def job_delete(request, pk):
    job = get_object_or_404(JobPosting, pk=pk)

    job_title = job.title
    job.delete()

    messages.success(
        request,
        f'"{job_title}" has been deleted successfully.'
    )

    return redirect("main:job_manager")

# ---------------- CANDIDATE MODERATION ----------------

@employee_access_required
def candidate_applications(request):
    applications = JobApplication.objects.filter(
        is_submitted=True,
        email_verified=True
    ).select_related("job", "job__company")

    company_id = request.GET.get("company")
    job_id = request.GET.get("job")
    status = request.GET.get("status")
    search = request.GET.get("q", "").strip()

    if company_id:
        applications = applications.filter(job__company_id=company_id)

    if job_id:
        applications = applications.filter(job_id=job_id)

    if status:
        applications = applications.filter(status=status)

    if search:
        applications = applications.filter(
            Q(full_name__icontains=search)
            | Q(email__icontains=search)
            | Q(job__title__icontains=search)
        )

    return render(request, "careers/candidate_applications.html", {
        "applications": applications,
        "companies": Company.objects.filter(is_active=True),
        "jobs": JobPosting.objects.all(),
        "selected_company": company_id,
        "selected_job": job_id,
        "selected_status": status,
        "search": search,
        "status_choices": JobApplication.STATUS_CHOICES,
    })


@employee_access_required
def application_review(request, pk):
    application = get_object_or_404(
        JobApplication.objects.select_related(
            "job", "job__company"
        ),
        pk=pk,
        is_submitted=True,
        email_verified=True
    )

    if request.method == "POST":
        form = ApplicationModerationForm(
            request.POST,
            instance=application
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Candidate application updated.")
            return redirect("main:candidate_applications")
    else:
        form = ApplicationModerationForm(instance=application)

    return render(request, "careers/application_review.html", {
        "application": application,
        "form": form,
    })


import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.core.mail import send_mail
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import ContactInquiry, ContactOTP
from .forms import ContactForm, ContactOTPVerifyForm


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            # Remove previous pending OTPs for this email.
            ContactOTP.objects.filter(email=data["email"]).delete()

            otp = str(secrets.randbelow(900000) + 100000)
            now = timezone.now()

            pending = ContactOTP.objects.create(
                name=data["name"],
                email=data["email"],
                phone=data["phone"],
                subject=data["subject"],
                message=data["message"],
                otp_hash=make_password(otp),
                expires_at=now + timedelta(
                    minutes=getattr(
                        settings,
                        "CONTACT_OTP_EXPIRY_MINUTES",
                        5
                    )
                ),
                last_sent_at=now,
            )

            try:
                send_mail(
                    subject="Eternal Group - Email Verification",
                    message=(
                        f"Hello {pending.name},\n\n"
                        f"Your email verification OTP is: {otp}\n\n"
                        "This OTP expires in 5 minutes.\n"
                        "If you did not request this verification, "
                        "please ignore this email.\n\n"
                        "Regards,\nEternal Group"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[pending.email],
                    fail_silently=False,
                )
            except Exception:
                pending.delete()
                form.add_error(
                    None,
                    "Unable to send verification email. Please try again later."
                )
            else:
                request.session["contact_otp_id"] = pending.pk
                messages.success(
                    request,
                    "OTP sent successfully. Please verify your email."
                )
                return redirect("main:contact_verify")

    else:
        form = ContactForm()

    return render(request, "main/contact.html", {
        "form": form,
    })



def contact_verify(request):
    pending_id = request.session.get("contact_otp_id")

    if not pending_id:
        messages.error(
            request,
            "Please submit the contact form first."
        )
        return redirect("main:contact")

    pending = get_object_or_404(
        ContactOTP,
        pk=pending_id
    )

    if request.method == "POST":
        form = ContactOTPVerifyForm(request.POST)

        if form.is_valid():

            if timezone.now() > pending.expires_at:
                pending.delete()
                request.session.pop("contact_otp_id", None)

                messages.error(
                    request,
                    "OTP expired. Please submit the contact form again."
                )
                return redirect("main:contact")

            if pending.attempts >= 5:
                pending.delete()
                request.session.pop("contact_otp_id", None)

                messages.error(
                    request,
                    "Too many incorrect attempts. Please submit the form again."
                )
                return redirect("main:contact")

            pending.attempts += 1
            pending.save(update_fields=["attempts"])

            if check_password(
                form.cleaned_data["otp"],
                pending.otp_hash
            ):

                # Save the enquiry only after successful OTP verification.
                with transaction.atomic():

                    inquiry = ContactInquiry.objects.create(
                        name=pending.name,
                        email=pending.email,
                        phone=pending.phone,
                        subject=pending.subject,
                        message=pending.message,
                        email_verified=True,
                    )

                    pending.delete()

                request.session.pop("contact_otp_id", None)

                # Notify all active superusers.
                notify_superusers(
                    subject=(
                        f"New Contact Enquiry Received - "
                        f"{inquiry.subject}"
                    ),
                    message=(
                        "A new contact enquiry has been successfully submitted.\n\n"

                        "CONTACT DETAILS\n"
                        "------------------------------\n"
                        f"Name: {inquiry.name}\n"
                        f"Email: {inquiry.email}\n"
                        f"Phone: {inquiry.phone}\n"
                        f"Subject: {inquiry.subject}\n"
                        f"Email Verified: Yes\n"
                        f"Submitted On: {inquiry.created_at}\n\n"

                        "MESSAGE\n"
                        "------------------------------\n"
                        f"{inquiry.message}\n\n"

                        "Please log in to the Eternal Group Admin Dashboard "
                        "to review this enquiry."
                    )
                )

                # Keep your existing visitor notification.
                try:
                    send_mail(
                        subject="Eternal Group - Enquiry Received",
                        message=(
                            f"Hello {inquiry.name},\n\n"
                            "Thank you for contacting Eternal Group.\n"
                            "Your enquiry has been received successfully. "
                            "Our team will get back to you soon.\n\n"
                            "Regards,\n"
                            "Eternal Group"
                        ),
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[inquiry.email],
                        fail_silently=True,
                    )
                except Exception:
                    pass

                messages.success(
                    request,
                    "Your enquiry has been submitted successfully!"
                )

                return redirect("main:contact_success")

            form.add_error(
                "otp",
                "Incorrect OTP. Please try again."
            )

    else:
        form = ContactOTPVerifyForm()

    return render(
        request,
        "main/contact_verify.html",
        {
            "form": form,
            "email": pending.email,
            "expires_at": pending.expires_at,
        }
    )

@require_POST
def contact_resend_otp(request):
    pending_id = request.session.get("contact_otp_id")

    if not pending_id:
        messages.error(request, "Please submit the contact form again.")
        return redirect("main:contact")

    pending = get_object_or_404(ContactOTP, pk=pending_id)
    now = timezone.now()

    if now > pending.expires_at:
        pending.delete()
        request.session.pop("contact_otp_id", None)
        messages.error(request, "Your OTP has expired. Please start again.")
        return redirect("main:contact")

    resend_seconds = getattr(
        settings,
        "CONTACT_OTP_RESEND_SECONDS",
        60
    )

    elapsed = (now - pending.last_sent_at).total_seconds()

    if elapsed < resend_seconds:
        remaining = int(resend_seconds - elapsed)
        messages.error(
            request,
            f"Please wait {remaining} seconds before requesting another OTP."
        )
        return redirect("main:contact_verify")

    otp = str(secrets.randbelow(900000) + 100000)

    pending.otp_hash = make_password(otp)
    pending.last_sent_at = now
    pending.expires_at = now + timedelta(
        minutes=getattr(settings, "CONTACT_OTP_EXPIRY_MINUTES", 5)
    )
    pending.attempts = 0
    pending.save()

    try:
        send_mail(
            subject="Eternal Group - New Verification OTP",
            message=(
                f"Hello {pending.name},\n\n"
                f"Your new verification OTP is: {otp}\n"
                "This OTP expires in 5 minutes.\n\n"
                "Regards,\nEternal Group"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[pending.email],
            fail_silently=False,
        )
    except Exception:
        messages.error(request, "Unable to send OTP. Please try again.")
    else:
        messages.success(request, "A new OTP has been sent.")

    return redirect("main:contact_verify")


def contact_success(request):
    return render(request, "main/contact_success.html")

from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.core.mail import send_mail
from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.views.decorators.http import require_POST
from django.db.models import Q


@login_required
@employee_access_required
def contact_enquiries(request):

    if request.method == "POST":
        action = request.POST.get("action")
        inquiry_id = request.POST.get("inquiry_id")

        inquiry = get_object_or_404(ContactInquiry, pk=inquiry_id)

        if action == "reply":
            reply_message = request.POST.get("reply_message", "").strip()

            if not reply_message:
                messages.error(request, "Please enter a reply message.")
            else:
                try:
                    send_mail(
                        subject=f"Re: {inquiry.subject}",
                        message=(
                            f"Hello {inquiry.name},\n\n"
                            f"{reply_message}\n\n"
                            "Regards,\n"
                            "Eternal Group"
                        ),
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[inquiry.email],
                        fail_silently=False,
                    )

                    messages.success(
                        request,
                        f"Reply successfully sent to {inquiry.email}."
                    )

                except Exception:
                    messages.error(
                        request,
                        "Unable to send the reply. Check your email configuration."
                    )

        elif action == "mark_read":
            inquiry.is_read = True
            inquiry.save(update_fields=["is_read"])
            messages.success(request, "Enquiry marked as read.")

        elif action == "mark_unread":
            inquiry.is_read = False
            inquiry.save(update_fields=["is_read"])
            messages.success(request, "Enquiry marked as unread.")

        elif action == "delete":
            inquiry.delete()
            messages.success(request, "Enquiry deleted successfully.")

        return redirect("main:contact_enquiries")

    search_query = request.GET.get("q", "").strip()
    selected_tab = request.GET.get("status", "unread")

    enquiries = ContactInquiry.objects.all().order_by("-created_at")

    if search_query:
        enquiries = enquiries.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(subject__icontains=search_query) |
            Q(message__icontains=search_query)
        )

    if selected_tab == "read":
        enquiries = enquiries.filter(is_read=True)
    elif selected_tab == "all":
        pass
    else:
        selected_tab = "unread"
        enquiries = enquiries.filter(is_read=False)

    context = {
        "enquiries": enquiries,
        "search_query": search_query,
        "selected_tab": selected_tab,
        "total_enquiries": ContactInquiry.objects.count(),
        "unread_enquiries": ContactInquiry.objects.filter(is_read=False).count(),
        "read_enquiries": ContactInquiry.objects.filter(is_read=True).count(),
    }

    return render(
        request,
        "main/admin/contact_enquiries.html",
        context
    )

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Client, Testimonial
from .forms import ClientForm, TestimonialForm


@login_required
def clients_testimonials_manager(request):

    # ---------------------------------
    # HANDLE ALL POST ACTIONS
    # ---------------------------------

    if request.method == "POST":

        action = request.POST.get("action")

        # ADD / UPDATE CLIENT
        if action == "save_client":

            client_id = request.POST.get("client_id")

            instance = None

            if client_id:
                instance = get_object_or_404(Client, pk=client_id)

            form = ClientForm(
                request.POST,
                request.FILES,
                instance=instance
            )

            if form.is_valid():
                form.save()

                messages.success(
                    request,
                    "Client saved successfully."
                )

                return redirect("main:clients_testimonials_manager")

            # Keep validation errors visible in the client form.
            context = build_clients_testimonials_context(
                client_form=form
            )

            return render(
                request,
                "website/admin/clients_testimonials.html",
                context
            )

        # DELETE CLIENT
        elif action == "delete_client":

            client = get_object_or_404(
                Client,
                pk=request.POST.get("client_id")
            )

            client.delete()

            messages.success(
                request,
                "Client deleted successfully."
            )

            return redirect("main:clients_testimonials_manager")

        # ADD / UPDATE TESTIMONIAL
        elif action == "save_testimonial":

            testimonial_id = request.POST.get("testimonial_id")

            instance = None

            if testimonial_id:
                instance = get_object_or_404(
                    Testimonial,
                    pk=testimonial_id
                )

            form = TestimonialForm(
                request.POST,
                request.FILES,
                instance=instance
            )

            if form.is_valid():
                form.save()

                messages.success(
                    request,
                    "Testimonial saved successfully."
                )

                return redirect("main:clients_testimonials_manager")

            context = build_clients_testimonials_context(
                testimonial_form=form
            )

            return render(
                request,
                "website/admin/clients_testimonials.html",
                context
            )

        # DELETE TESTIMONIAL
        elif action == "delete_testimonial":

            testimonial = get_object_or_404(
                Testimonial,
                pk=request.POST.get("testimonial_id")
            )

            testimonial.delete()

            messages.success(
                request,
                "Testimonial deleted successfully."
            )

            return redirect("main:clients_testimonials_manager")

    # ---------------------------------
    # HANDLE EDIT SELECTIONS
    # ---------------------------------

    edit_client_id = request.GET.get("edit_client")
    edit_testimonial_id = request.GET.get("edit_testimonial")

    client_instance = None
    testimonial_instance = None

    if edit_client_id:
        client_instance = get_object_or_404(
            Client,
            pk=edit_client_id
        )

    if edit_testimonial_id:
        testimonial_instance = get_object_or_404(
            Testimonial,
            pk=edit_testimonial_id
        )

    return render(
        request,
        "website/admin/clients_testimonials.html",
        build_clients_testimonials_context(
            client_instance=client_instance,
            testimonial_instance=testimonial_instance
        )
    )


def build_clients_testimonials_context(
    client_instance=None,
    testimonial_instance=None,
    client_form=None,
    testimonial_form=None
):

    clients = Client.objects.all().order_by(
        "company",
        "display_order",
        "name"
    )

    testimonials = Testimonial.objects.all().order_by(
        "company",
        "display_order",
        "-created_at"
    )

    if client_form is None:
        client_form = ClientForm(instance=client_instance)

    if testimonial_form is None:
        testimonial_form = TestimonialForm(
            instance=testimonial_instance
        )

    return {
        "clients": clients,
        "testimonials": testimonials,

        "client_form": client_form,
        "testimonial_form": testimonial_form,

        "editing_client": client_instance,
        "editing_testimonial": testimonial_instance,

        "total_clients": clients.count(),
        "active_clients": clients.filter(is_active=True).count(),

        "total_testimonials": testimonials.count(),
        "active_testimonials": testimonials.filter(
            is_active=True
        ).count(),
    }


from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import ProjectEnquiry, Company


@staff_member_required
def project_enquiries_manager(request):

    enquiries = ProjectEnquiry.objects.select_related(
        "project",
        "project__company"
    ).order_by("-created_at")

    # Search
    search = request.GET.get("search", "").strip()
    company_filter = request.GET.get("company", "")
    read_filter = request.GET.get("read", "")

    if search:
        enquiries = enquiries.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search) |
            Q(phone__icontains=search) |
            Q(subject__icontains=search) |
            Q(message__icontains=search) |
            Q(project__title__icontains=search)
        )

    # Company filter
    if company_filter:
        enquiries = enquiries.filter(
            project__company__slug=company_filter
        )

    # Read status filter
    if read_filter == "read":
        enquiries = enquiries.filter(is_read=True)

    elif read_filter == "unread":
        enquiries = enquiries.filter(is_read=False)

    # Statistics
    total_enquiries = ProjectEnquiry.objects.count()
    unread_enquiries = ProjectEnquiry.objects.filter(
        is_read=False
    ).count()

    read_enquiries = ProjectEnquiry.objects.filter(
        is_read=True
    ).count()

    companies = Company.objects.filter(
        projects__enquiries__isnull=False
    ).distinct().order_by("name")

    context = {
        "enquiries": enquiries,
        "companies": companies,

        "search": search,
        "company_filter": company_filter,
        "read_filter": read_filter,

        "total_enquiries": total_enquiries,
        "unread_enquiries": unread_enquiries,
        "read_enquiries": read_enquiries,
        "filtered_count": enquiries.count(),
    }

    return render(
        request,
        "website/admin/project_enquiries.html",
        context
    )


@staff_member_required
@require_POST
def project_enquiry_action(request, pk):

    enquiry = get_object_or_404(ProjectEnquiry, pk=pk)

    action = request.POST.get("action")

    if action == "toggle_read":

        enquiry.is_read = not enquiry.is_read
        enquiry.save(update_fields=["is_read"])

        messages.success(
            request,
            "Enquiry marked as " +
            ("read." if enquiry.is_read else "unread.")
        )

    elif action == "mark_read":

        enquiry.is_read = True
        enquiry.save(update_fields=["is_read"])

        messages.success(request, "Enquiry marked as read.")

    elif action == "delete":

        enquiry.delete()

        messages.success(request, "Project enquiry deleted successfully.")

    return redirect("main:project_enquiries_manager")

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.utils import timezone
from django.db.models import Q

from .models import Blog
from .forms import BlogForm


# =====================================================
# PUBLIC BLOG LISTING
# =====================================================

def blog_list(request):

    blogs = Blog.objects.filter(status='published')

    category = request.GET.get('category')
    search = request.GET.get('q')

    if category:
        blogs = blogs.filter(category__iexact=category)

    if search:
        blogs = blogs.filter(
            Q(title__icontains=search) |
            Q(short_description__icontains=search) |
            Q(content__icontains=search) |
            Q(category__icontains=search)
        )

    featured_blog = Blog.objects.filter(
        status='published',
        is_featured=True
    ).first()

    categories = (
        Blog.objects.filter(status='published')
        .values_list('category', flat=True)
        .distinct()
    )

    paginator = Paginator(blogs, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'featured_blog': featured_blog,
        'categories': categories,
        'selected_category': category,
        'search_query': search,
    }

    return render(request, 'blogs/blog_list.html', context)


# =====================================================
# PUBLIC BLOG DETAIL
# =====================================================

def blog_detail(request, slug):

    blog = get_object_or_404(
        Blog,
        slug=slug,
        status='published'
    )

    related_blogs = Blog.objects.filter(
        status='published',
        category=blog.category
    ).exclude(pk=blog.pk)[:3]

    context = {
        'blog': blog,
        'related_blogs': related_blogs,
    }

    return render(request, 'blogs/blog_detail.html', context)


# =====================================================
# ADMIN BLOG CRUD - SINGLE TEMPLATE
# =====================================================

@staff_member_required
def blog_manage(request, action='list', pk=None):

    blog = None
    form = None

    if action == 'create':
        if request.method == 'POST':
            form = BlogForm(request.POST, request.FILES)

            if form.is_valid():
                blog = form.save(commit=False)
                blog.author = request.user

                if blog.status == 'published' and not blog.published_at:
                    blog.published_at = timezone.now()

                blog.save()

                messages.success(request, 'Blog created successfully.')
                return redirect('main:blog_manage')

        else:
            form = BlogForm()

    elif action == 'edit':
        blog = get_object_or_404(Blog, pk=pk)

        if request.method == 'POST':
            form = BlogForm(
                request.POST,
                request.FILES,
                instance=blog
            )

            if form.is_valid():
                blog = form.save(commit=False)

                if blog.status == 'published' and not blog.published_at:
                    blog.published_at = timezone.now()

                blog.save()

                messages.success(request, 'Blog updated successfully.')
                return redirect('main:blog_manage')

        else:
            form = BlogForm(instance=blog)

    elif action == 'delete':
        blog = get_object_or_404(Blog, pk=pk)

        if request.method == 'POST':
            blog.delete()
            messages.success(request, 'Blog deleted successfully.')
            return redirect('main:blog_manage')

    elif action != 'list':
        return redirect('main:blog_manage')

    blogs = Blog.objects.all()

    search = request.GET.get('q')
    if search:
        blogs = blogs.filter(
            Q(title__icontains=search) |
            Q(category__icontains=search)
        )

    context = {
        'action': action,
        'blog': blog,
        'form': form,
        'blogs': blogs,
        'total_blogs': Blog.objects.count(),
        'published_count': Blog.objects.filter(status='published').count(),
        'draft_count': Blog.objects.filter(status='draft').count(),
    }

    return render(request, 'blogs/admin_blog.html', context)

from django.shortcuts import render


def privacy_policy(request):
    return render(request, "website/legal/privacy_policy.html")


def terms_conditions(request):
    return render(request, "website/legal/terms_conditions.html")


def cookie_policy(request):
    return render(request, "website/legal/cookie_policy.html")


def disclaimer(request):
    return render(request, "website/legal/disclaimer.html")


def refund_policy(request):
    return render(request, "website/legal/refund_policy.html")


def faqs(request):
    return render(request, "website/legal/faqs.html")


def sitemap_page(request):
    return render(request, "website/legal/sitemap.html")

from django.shortcuts import render


def eternal_engineering_solutions(request):
    return render(
        request,
        "website/eternal_engineering_about.html"
    )