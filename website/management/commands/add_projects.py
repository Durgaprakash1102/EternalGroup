
from django.core.management.base import BaseCommand, CommandError
from django.utils.text import slugify

from website.models import Company, Project


class Command(BaseCommand):
    help = "Add Eternal Infra projects"

    def handle(self, *args, **options):

        # Find Eternal Infra company
        company = Company.objects.filter(
            name__icontains="Eternal"
        ).filter(
            name__icontains="Infra"
        ).first()

        if not company:
            raise CommandError(
                "Eternal Infra company not found. "
                "Please check the Company records."
            )

        projects = [
            {
                "title": "Eternal City",
                "location": "Warangal",
                "short_description": (
                    "Explore Eternal City, a residential project "
                    "featured in the Eternal Group portfolio."
                ),
                "description": (
                    "Eternal City is a residential project listed "
                    "in the Eternal Group portfolio at Warangal."
                ),
                "is_featured": True,
                "display_order": 1,
            },
            {
                "title": "Mokila Luxury Villas",
                "location": "Mokila, Hyderabad",
                "short_description": (
                    "Discover Mokila Luxury Villas, a residential "
                    "project featured in the Eternal Group portfolio."
                ),
                "description": (
                    "Mokila Luxury Villas is a residential project "
                    "listed in the Eternal Group portfolio."
                ),
                "is_featured": True,
                "display_order": 2,
            },
            {
                "title": "Bowrampet Custom Built Homes",
                "location": "Bowrampet, Hyderabad",
                "short_description": (
                    "Custom-built residential homes in Bowrampet."
                ),
                "description": (
                    "Bowrampet Custom Built Homes is a residential "
                    "project listed in the Eternal Group portfolio."
                ),
                "is_featured": True,
                "display_order": 3,
            },
            {
                "title": "Madikonda Township Open Plots",
                "location": "Madikonda, Warangal",
                "short_description": (
                    "A township and open-plots project listed "
                    "in the Eternal Group portfolio."
                ),
                "description": (
                    "Madikonda Township Open Plots is a project "
                    "listed in the Eternal Group portfolio."
                ),
                "is_featured": False,
                "display_order": 4,
            },
            {
                "title": "Shyampet G+10 Floor Apartment",
                "location": "Shyampet",
                "short_description": (
                    "A G+10 floor apartment project listed "
                    "in the Eternal Group portfolio."
                ),
                "description": (
                    "Shyampet G+10 Floor Apartment is a project "
                    "listed in the Eternal Group portfolio."
                ),
                "is_featured": False,
                "display_order": 5,
            },
            {
                "title": "Gopal Pur Open Plots",
                "location": "Gopal Pur",
                "short_description": (
                    "An open-plots project listed in the "
                    "Eternal Group portfolio."
                ),
                "description": (
                    "Gopal Pur Open Plots is a project listed "
                    "in the Eternal Group portfolio."
                ),
                "is_featured": False,
                "display_order": 6,
            },
            {
                "title": "Subhanpur Open Plots",
                "location": "Subhanpur",
                "short_description": (
                    "An open-plots project listed in the "
                    "Eternal Group portfolio."
                ),
                "description": (
                    "Subhanpur Open Plots is a project listed "
                    "in the Eternal Group portfolio."
                ),
                "is_featured": False,
                "display_order": 7,
            },
        ]

        created_count = 0
        updated_count = 0

        for data in projects:
            title = data["title"]
            slug = slugify(title)

            project, created = Project.objects.update_or_create(
                company=company,
                slug=slug,
                defaults={
                    "title": title,
                    "location": data["location"],
                    "short_description": data["short_description"],
                    "description": data["description"],
                    "is_featured": data["is_featured"],
                    "display_order": data["display_order"],
                    "is_published": True,
                }
            )

            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f"Created: {title}")
                )
            else:
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(f"Updated: {title}")
                )

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                f"Projects completed. Created: {created_count}, "
                f"Updated: {updated_count}"
            )
        )
