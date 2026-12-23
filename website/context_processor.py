
from django.urls import reverse
from .models import Company, Project


def project_navigation(request):

    # Only companies having at least one published project
    companies = Company.objects.filter(
        is_active=True,
        projects__is_published=True
    ).distinct().order_by("name")

    project_navigation_companies = []

    for company in companies:

        projects = Project.objects.filter(
            company=company,
            is_published=True
        ).order_by("display_order", "title")

        # Extra safety: skip companies without published projects
        if not projects.exists():
            continue

        project_navigation_companies.append({
            "object": company,

            "url": reverse(
                "main:company_projects",
                kwargs={
                    "company_slug": company.slug
                }
            ),

            "projects": [
                {
                    "object": project,
                    "url": reverse(
                        "main:project_detail",
                        kwargs={
                            "company_slug": company.slug,
                            "project_slug": project.slug,
                        }
                    ),
                }
                for project in projects
            ],
        })

    return {
        "project_navigation_companies": project_navigation_companies
    }
