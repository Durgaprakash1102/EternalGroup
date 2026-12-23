from django import template

from website.models import Client, Testimonial

register = template.Library()


@register.inclusion_tag(
    "website/includes/client_logos.html"
)
def show_clients(company="all"):

    clients = Client.objects.filter(
        is_active=True
    )

    if company != "all":
        clients = clients.filter(
            company=company
        )

    return {
        "clients": clients.order_by(
            "display_order",
            "name"
        ),
        "company": company,
    }


@register.inclusion_tag(
    "website/includes/testimonials.html"
)
def show_testimonials(company="all"):

    testimonials = Testimonial.objects.filter(
        is_active=True
    )

    if company != "all":
        testimonials = testimonials.filter(
            company=company
        )

    return {
        "testimonials": testimonials.order_by(
            "display_order",
            "-created_at"
        ),
        "company": company,
    }