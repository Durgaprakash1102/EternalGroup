
from django.core.management.base import BaseCommand
from website.models import Industry


class Command(BaseCommand):
    help = "Populate the database with sample industries"

    def handle(self, *args, **options):

        industries = [
            {
                "name": "Information Technology",
                "short_description": "Technology solutions, software development and digital transformation.",
                "description": "Delivering innovative IT solutions, software development, cloud computing, automation and digital transformation services.",
            },
            {
                "name": "Real Estate & Infrastructure",
                "short_description": "Building infrastructure and creating modern spaces.",
                "description": "Providing real estate development, infrastructure planning, construction and property solutions.",
            },
            {
                "name": "Healthcare",
                "short_description": "Technology-driven solutions for healthcare organizations.",
                "description": "Supporting healthcare providers through digital solutions, operational improvements and technology services.",
            },
            {
                "name": "Education",
                "short_description": "Enabling learning through innovative solutions.",
                "description": "Supporting educational institutions with modern technology, infrastructure and learning solutions.",
            },
            {
                "name": "Manufacturing",
                "short_description": "Supporting industrial growth and operational excellence.",
                "description": "Providing solutions that improve manufacturing operations, productivity and business efficiency.",
            },
            {
                "name": "Banking & Finance",
                "short_description": "Digital solutions for financial institutions.",
                "description": "Helping financial organizations improve operations, customer experiences and digital capabilities.",
            },
            {
                "name": "Retail & E-Commerce",
                "short_description": "Transforming retail experiences and commerce operations.",
                "description": "Supporting retail businesses through digital platforms, technology integration and operational solutions.",
            },
            {
                "name": "Hospitality",
                "short_description": "Solutions for hotels, restaurants and hospitality businesses.",
                "description": "Delivering solutions that enhance guest experiences, business operations and hospitality management.",
            },
            {
                "name": "Telecommunications",
                "short_description": "Technology solutions for connected businesses.",
                "description": "Supporting telecommunications businesses with technology, infrastructure and digital services.",
            },
            {
                "name": "Logistics & Transportation",
                "short_description": "Improving supply chains and transportation operations.",
                "description": "Providing solutions for logistics management, transportation, supply chain optimization and operational efficiency.",
            },
        ]

        created_count = 0
        updated_count = 0

        for order, item in enumerate(industries, start=1):

            _, created = Industry.objects.update_or_create(
                name=item["name"],
                defaults={
                    "short_description": item["short_description"],
                    "description": item["description"],
                    "display_order": order,
                    "is_active": True,
                }
            )

            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Industries populated successfully! "
                f"Created: {created_count}, "
                f"Updated: {updated_count}, "
                f"Total: {Industry.objects.count()}"
            )
        )
