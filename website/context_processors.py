
from collections import defaultdict
from django.urls import reverse

from website.models import Company, ServiceCategory, Service


def global_service_navigation(request):

    companies = Company.objects.filter(
        is_active=True
    ).order_by("name")

    categories = ServiceCategory.objects.filter(
        is_active=True,
        company__is_active=True
    ).select_related(
        "company"
    ).order_by(
        "company__name",
        "display_order",
        "title"
    )

    services = Service.objects.filter(
        is_active=True,
        company__is_active=True,
        category__is_active=True
    ).select_related(
        "company",
        "category",
        "parent_service"
    ).order_by(
        "display_order",
        "title"
    )

    services_by_category = defaultdict(list)

    for service in services:
        services_by_category[service.category_id].append(service)

    categories_by_company = defaultdict(list)

    for category in categories:

        category_services = services_by_category.get(
            category.id, []
        )

        service_items = []

        for service in category_services:

            if service.parent_service_id:
                continue

            service_items.append({
                "object": service,
                "url": reverse(
                    "main:service_detail",
                    kwargs={
                        "company_slug": category.company.slug,
                        "service_slug": service.slug,
                    }
                )
            })

        categories_by_company[category.company_id].append({
            "object": category,
            "url": reverse(
                "main:company_services",
                kwargs={
                    "company_slug": category.company.slug,
                }
            ),
            "services": service_items,
        })

    navigation_companies = []

    for company in companies:

        company_categories = categories_by_company.get(
            company.id, []
        )

        if company_categories:

            navigation_companies.append({
                "object": company,
                "url": reverse(
                    "main:company_services",
                    kwargs={
                        "company_slug": company.slug,
                    }
                ),
                "categories": company_categories,
            })

    return {
        "service_navigation_companies": navigation_companies,
    }
