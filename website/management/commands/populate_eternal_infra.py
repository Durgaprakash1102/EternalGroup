
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import PurePosixPath
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.db import transaction

from website.models import (
    Company,
    ServiceCategory,
    Service,
    ServiceSection,
    ServiceSectionItem,
)


BASE_URL = "https://eternalinfra.com/wp-content/uploads/2024/07/"

CATEGORY_DATA = [
    {
        "title": "Real Estate Services",
        "slug": "real-estate-services",
        "image": BASE_URL + "buy.png",
        "description": (
            "At Eternal Homes Infra & Realty, we offer comprehensive real "
            "estate services tailored to meet your needs. Whether you're "
            "looking to buy, sell, or rent, our experts are here to assist you. "
            "Our deep market knowledge and client-focused approach ensure "
            "that you receive the best possible service and outcomes."
        ),
        "services": [
            {
                "title": "Residential Sales",
                "description": "Find your dream home with our extensive listings.",
            },
            {
                "title": "Commercial Sales",
                "description": "Explore profitable commercial properties.",
            },
            {
                "title": "Property Management",
                "description": "Efficient management of your investments.",
            },
            {
                "title": "Rental Services",
                "description": "Smooth and hassle-free rental experiences.",
            },
        ],
    },
    {
        "title": "Construction & Development",
        "slug": "construction-development",
        "image": BASE_URL + "construction-development.jpg",
        "description": (
            "Eternal Homes Infra & Realty excels in construction and "
            "development projects. We use the latest technology and "
            "sustainable practices to ensure quality, efficiency, and "
            "environmental responsibility in all our projects."
        ),
        "services": [
            {
                "title": "Residential Construction",
                "description": "Building beautiful homes tailored to your needs.",
            },
            {
                "title": "Commercial Construction",
                "description": (
                    "Developing functional and aesthetically pleasing "
                    "commercial spaces."
                ),
            },
            {
                "title": "Project Management",
                "description": (
                    "Overseeing every phase from planning to completion."
                ),
            },
            {
                "title": "Renovations & Remodeling",
                "description": (
                    "Transforming existing spaces into modern masterpieces."
                ),
            },
        ],
    },
    {
        "title": "Consultation Services",
        "slug": "consultation-services",
        "image": BASE_URL + "consulting-services.jpg",
        "description": (
            "Navigating the real estate and construction landscape can be "
            "complex. Our consultation services are designed to provide you "
            "with the insights and guidance you need."
        ),
        "services": [
            {
                "title": "Property Valuation",
                "description": (
                    "Accurate property valuation is crucial for making "
                    "informed real estate decisions. Our experts provide "
                    "comprehensive evaluations, considering market trends, "
                    "property conditions, and other critical factors to "
                    "determine the true value of your property."
                ),
            },
            {
                "title": "Legal Advice",
                "description": (
                    "Navigating the legal aspects of real estate transactions "
                    "can be complex. Our consultation services include expert "
                    "legal advice to ensure all your transactions are "
                    "compliant with current laws and regulations. We help you "
                    "understand contracts, property laws, and other legal "
                    "matters to protect your interests."
                ),
            },
            {
                "title": "Investment Planning",
                "description": (
                    "Whether you are a first-time buyer or an experienced "
                    "investor, our investment planning services are designed "
                    "to help you maximize your returns. We offer strategic "
                    "guidance and personalized advice, taking into account "
                    "your financial goals and market conditions, to help you "
                    "make the best investment decisions."
                ),
            },
            {
                "title": "Expert Guidance",
                "description": (
                    "At Eternal Homes, we believe that informed decisions are "
                    "the foundation of successful real estate ventures. Our "
                    "team provides expert guidance and tailored advice to "
                    "help you navigate the complexities of the real estate "
                    "market with confidence."
                ),
            },
        ],
    },
]


def download_image(image_field, url):
    """Download an external image into an ImageField if it is empty."""
    if not url or image_field:
        return False

    try:
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
        )

        with urlopen(request, timeout=25) as response:
            content = response.read()

        filename = PurePosixPath(url.split("?")[0]).name
        image_field.save(filename, ContentFile(content), save=False)
        return True

    except (HTTPError, URLError, TimeoutError, ValueError) as exc:
        print(f"  Image download failed: {url} ({exc})")
        return False


def create_section(service, section_type, heading, content="",
                   image_url="", layout="full", order=0):
    section, _ = ServiceSection.objects.update_or_create(
        service=service,
        section_type=section_type,
        heading=heading,
        defaults={
            "content": content,
            "layout_style": layout,
            "display_order": order,
            "is_active": True,
        },
    )

    changed = download_image(section.image, image_url)
    if changed:
        section.save(update_fields=["image"])

    return section


def sync_items(section, items):
    """Create/update the supplied items and remove obsolete items."""
    keep_titles = []

    for index, item in enumerate(items, start=1):
        title = item["title"]
        keep_titles.append(title)

        ServiceSectionItem.objects.update_or_create(
            section=section,
            title=title,
            defaults={
                "description": item.get("description", ""),
                "icon": item.get("icon", ""),
                "display_order": index,
                "is_active": True,
            },
        )

    section.items.exclude(title__in=keep_titles).delete()


class Command(BaseCommand):
    help = "Populate Eternal Homes Infra & Realty services and content"

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(
            self.style.NOTICE("Populating Eternal Homes Infra & Realty...")
        )

        company, _ = Company.objects.update_or_create(
            slug="eternal-homes-infra-realty",
            defaults={
                "name": "Eternal Homes Infra & Realty",
                "description": (
                    "Eternal Homes Infra & Realty provides real estate, "
                    "construction, development, and consultation services."
                ),
                "is_active": True,
            },
        )

        for category_index, category_data in enumerate(
            CATEGORY_DATA, start=1
        ):
            category, _ = ServiceCategory.objects.update_or_create(
                company=company,
                slug=category_data["slug"],
                defaults={
                    "title": category_data["title"],
                    "description": category_data["description"],
                    "display_order": category_index,
                    "is_active": True,
                },
            )

            if download_image(category.image, category_data["image"]):
                category.save(update_fields=["image"])

            self.stdout.write(
                self.style.SUCCESS(f"Category: {category.title}")
            )

            for service_index, service_data in enumerate(
                category_data["services"], start=1
            ):
                service_slug = (
                    service_data["title"]
                    .lower()
                    .replace("&", "and")
                    .replace("/", "-")
                    .replace(" ", "-")
                )

                service, _ = Service.objects.update_or_create(
                    company=company,
                    slug=service_slug,
                    defaults={
                        "category": category,
                        "title": service_data["title"],
                        "short_description": service_data["description"],
                        "description": service_data["description"],
                        "display_order": service_index,
                        "is_active": True,
                        "is_featured": False,
                        "seo_title": service_data["title"],
                        "seo_description": service_data["description"][:300],
                    },
                )

                self.stdout.write(f"  Service: {service.title}")

                # Consultation service descriptions are also stored
                # as individual introduction sections.
                if category.slug == "consultation-services":
                    create_section(
                        service=service,
                        section_type="intro",
                        heading=service.title,
                        content=service_data["description"],
                        order=1,
                    )

        # ---------------------------------------------------------
        # REAL ESTATE SERVICES - BUYING AND SELLING CONTENT
        # ---------------------------------------------------------

        residential = Service.objects.get(
            company=company,
            slug="residential-sales",
        )

        buying_section = create_section(
            residential,
            "image_text",
            "Buying Services",
            (
                "At Eternal Homes, we make the home buying process smooth "
                "and enjoyable. Our comprehensive services include "
                "personalized property searches, expert market analysis, "
                "and professional negotiation. Whether you're a first-time "
                "buyer or looking for an investment property, we are here "
                "to guide you every step of the way."
            ),
            layout="left",
            order=2,
        )

        selling_section = create_section(
            residential,
            "image_text",
            "Selling Services",
            (
                "Selling your property can be a complex process, but with "
                "Eternal Homes, you can rest assured that your home is in "
                "good hands. We offer strategic marketing, accurate property "
                "valuation, and skilled negotiation to ensure you get the "
                "best possible price. Our goal is to make the selling "
                "process efficient and rewarding."
            ),
            layout="right",
            order=3,
        )

        # ---------------------------------------------------------
        # CONSTRUCTION & DEVELOPMENT - DETAILED CONTENT
        # ---------------------------------------------------------

        residential_construction = Service.objects.get(
            company=company,
            slug="residential-construction",
        )

        custom_home = create_section(
            residential_construction,
            "image_text",
            "Custom Home Building",
            (
                "At Eternal Homes, we understand that your home is a "
                "reflection of your unique lifestyle and preferences. "
                "Our custom home building services are tailored to bring "
                "your vision to life. From initial design to final "
                "construction, we use the highest quality materials and "
                "the latest techniques to ensure your home is built to "
                "the highest standards."
            ),
            layout="left",
            order=1,
        )

        commercial_projects = create_section(
            residential_construction,
            "image_text",
            "Commercial Projects",
            (
                "Our expertise extends beyond residential construction to "
                "include a wide range of commercial projects. Whether you "
                "are looking to build an office space, retail center, or "
                "industrial facility, we have the skills and experience "
                "to deliver outstanding results. Our team works closely "
                "with clients to understand their business needs and "
                "create functional, aesthetically pleasing commercial spaces."
            ),
            layout="right",
            order=2,
        )

        open_plot = create_section(
            residential_construction,
            "image_text",
            "Open Plot Development",
            (
                "Eternal Homes specializes in developing open plots into "
                "thriving communities. We meticulously plan and execute "
                "every aspect of plot development, from infrastructure to "
                "landscaping, ensuring that each project meets our rigorous "
                "standards of quality and sustainability. Our goal is to "
                "create vibrant, well-connected neighborhoods that offer "
                "residents a superior quality of life."
            ),
            layout="left",
            order=3,
        )

        why_choose = create_section(
            residential_construction,
            "why_choose",
            "Why Choose Us?",
            (
                "We use the latest technology and sustainable practices "
                "to ensure quality, efficiency, and environmental "
                "responsibility in all our projects."
            ),
            layout="grid",
            order=4,
        )

        sync_items(
            why_choose,
            [
                {
                    "title": "Quality Materials",
                    "description": (
                        "We use only the finest materials in all our "
                        "projects, ensuring durability and long-lasting beauty."
                    ),
                },
                {
                    "title": "Innovative Techniques",
                    "description": (
                        "Our team stays at the forefront of industry trends "
                        "and techniques, employing the latest methods to "
                        "deliver superior results."
                    ),
                },
                {
                    "title": "Experienced Team",
                    "description": (
                        "Our seasoned professionals bring a wealth of "
                        "knowledge and expertise to every project, ensuring "
                        "meticulous attention to detail and exceptional "
                        "craftsmanship."
                    ),
                },
                {
                    "title": "Customer-Centric Approach",
                    "description": (
                        "At Eternal Homes, our clients are at the heart of "
                        "everything we do. We listen to your needs, "
                        "understand your vision, and work tirelessly to "
                        "exceed your expectations."
                    ),
                },
            ],
        )

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                "Eternal Homes Infra & Realty population completed."
            )
        )
        self.stdout.write(
            "Categories: 3 | Main service records: 12"
        )
