"""
Populate Eternal Homes Infra & Realty projects.

Run:
    python manage.py populate_eternal_infra_projects

This command uses the existing models in website.models:
    Company, Project, ProjectSection, ProjectSectionItem, ProjectGalleryImage

It is safe to run repeatedly: projects and sections are updated by stable slugs/headings,
and section items are synchronised by title. Existing unrelated records are not deleted.

External brochure/map URLs are stored in the relevant ProjectSection.content because
the current Project schema has no document/resource or external-URL fields.
Remote images are downloaded into the configured MEDIA_ROOT and assigned to ImageFields.
"""

from urllib.parse import urlparse
from pathlib import Path
import mimetypes
import os

import requests
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils.text import slugify

from website.models import (
    Company,
    Project,
    ProjectSection,
    ProjectSectionItem,
    ProjectGalleryImage,
)


COMPANY_NAME = "Eternal Homes Infra & Realty"
COMPANY_SLUG = "eternal-homes-infra-realty"

# Only images whose exact URLs were supplied by the user or found on the live site
# are included here. No guessed URLs are used.
PROJECTS = [
    {
        "slug": "sentience-custom-luxury-homes",
        "title": "Sentience Custom Luxury Homes",
        "category": "Custom Homes",
        "location": "Bowrampet, Hyderabad",
        "short_description": "Custom Built Luxury Villas @ Bowrampet, Hyderabad",
        "description": (
            "Nestled on 2 acres of land, ‘Sentience’ is an exclusive project "
            "featuring 24 custom luxury homes meticulously designed to break away "
            "from conventional villa concepts. These residences boast unique floor "
            "plans, stunning architectural facades, luxurious amenities, and an "
            "imposing entrance that sets them apart. The spacious open layout "
            "connects living and dining areas, enhanced by lofty ceilings for a "
            "contemporary and opulent ambiance. Our luxurious clubhouse is tailored "
            "exclusively for 24 families, setting us apart from other communities "
            "that typically offer similarly sized clubhouses with basic amenities "
            "for more families. The homes seamlessly blend interior spaces with the "
            "garden, welcoming an abundance of natural light and fresh air through "
            "ample openings and windows."
        ),
        "sections": [
            {
                "heading": "Project Overview",
                "type": "text",
                "content": (
                    "Nestled on 2 acres of land, ‘Sentience’ is an exclusive project "
                    "featuring 24 custom luxury homes meticulously designed to break "
                    "away from conventional villa concepts. These residences boast "
                    "unique floor plans, stunning architectural facades, luxurious "
                    "amenities, and an imposing entrance that sets them apart. The "
                    "spacious open layout connects living and dining areas, enhanced "
                    "by lofty ceilings for a contemporary and opulent ambiance. Our "
                    "luxurious clubhouse is tailored exclusively for 24 families, "
                    "setting us apart from other communities that typically offer "
                    "similarly sized clubhouses with basic amenities for more "
                    "families. The homes seamlessly blend interior spaces with the "
                    "garden, welcoming an abundance of natural light and fresh air "
                    "through ample openings and windows."
                ),
            },
            {
                "heading": "Specifications",
                "type": "highlights",
                "items": [
                    "Spread over 2 acres",
                    "24 luxurious custom homes",
                    "Land owned & Developed by Advaya",
                    "Approved by all major Banks",
                    "GHMC Approved",
                    "~10000 sqft clubhouse with pool, cafeteria, gym, kids area and party hall",
                    "Top-notch Security Features",
                    "100% Power Back up",
                    "100ft grand entrance Road",
                    "Green Buffer Zone",
                    "Pollution-free Environment",
                    "Quality Construction",
                    "Recreational activities",
                    "Pneumatic Water System",
                    "Well-ventilated villas",
                ],
            },
            {
                "heading": "Location Advantages",
                "type": "highlights",
                "content": (
                    "Bowrampet is adjacent to the Outer Ring Road, providing "
                    "connectivity to Hyderabad and its suburbs. A new exit to "
                    "Bowrampet was described on the source page as proposed. "
                    "A nearby reserve forest and educational institutions are "
                    "also highlighted."
                ),
                "items": [
                    "Outer Ring Road – adjacent to the project",
                    "New exit proposed for Bowrampet (as described in the supplied source content)",
                    "Oakridge International School Bachupally – 3.4 KMS",
                    "Delhi Public School Bachupally – 2.4 KMS",
                    "Ambitus World School, Bachupally – 2.7 KMS",
                    "Shantiniketan International School – 2.9 KMS",
                    "Vyasa Schools – 3.2 KMS",
                    "The Creek Planet School, Mercury Campus – 3.2 KMS",
                    "The Creek Planet School, Venus Campus – 4.5 KMS",
                    "The Creek International School – 3.5 KMS",
                    "Sikhara School Bachupally – Bowrampet – 1.8 KMS",
                    "Slate The School Bachupally – 0.5 KMS",
                    "Orchids International School Bachupally – 2.8 KMS",
                    "Sri Vidyanjali School – 1.5 KMS",
                    "Unicent School – 2.7 KM",
                    "Narayana CO School – 2.9 KMS",
                    "Silver Oaks International School – 4 KMS",
                    "Laurus Universal School – 3.9 KMS",
                    "Sri Sloka School – 2.9 KMS",
                    "Don Bosco School – 2.9 KMS",
                    "KKR’s Gowtham School – 2.8 KMS",
                    "Apollo Hospitals & ORR Emergency Trauma Center – 5.3 KMS",
                    "Sri Chaitanya Neon and Npl Academy – 0.5 KMS",
                    "Sri Chaitanya Agastya Campus – 3.7 KMS",
                    "Sri Chaitanya Junior College – 2 KMS",
                    "DRK College Of Engineering – 3.7 KMS",
                    "Vignan Jyothi College of Engineering – 4.7 KMS",
                    "Mallareddy University – 4.9 KMS",
                    "Institute of Aeronautical Engineering",
                    "Mallareddy Institute of Medical Sciences",
                    "Sri Chaitanya Degree College – 2.7 KMS",
                    "Sri Chaitanya IAC Academy – 2.7 KMS",
                    "Adarsh Cricket Academy",
                    "Thunder Skating Academy",
                    "Zion Sports and Swimming Academy",
                    "SPR Swimming Pool",
                    "REEDS Football Academy",
                    "Tech Mahindra SEZ – 5 KMS",
                    "Mahindra University – 5 KMS",
                    "Kandlakoya IT park – 15 Kms",
                    "Hi-Tech City – 18 KMS",
                ],
            },
            {
                "heading": "Amenities",
                "type": "amenities",
                "items": [
                    "Royal Entrance",
                    "Security Cabin",
                    "CCTV Surveillance",
                    "Jogging Track",
                    "Club House",
                    "Gymnasium",
                    "Indoor Games",
                    "Swimming Pool",
                    "Meditation Deck",
                    "Childrens Ground",
                    "Visitors Parking",
                    "Party Lawn",
                    "Orchard",
                    "Sr Citizen's Court",
                ],
            },
            {
                "heading": "East Facing Villa",
                "type": "gallery",
                "content": "Gallery section. Image filenames supplied: east-first, east-second, east-ground. Exact public image URLs were not available in the supplied content.",
                "items": ["east-first", "east-second", "east-ground"],
            },
            {
                "heading": "West Facing Villa",
                "type": "gallery",
                "content": "Gallery section. Image filenames supplied: west-first, west-second, west-ground1. Exact public image URLs were not available in the supplied content.",
                "items": ["west-first", "west-second", "west-ground1"],
            },
            {
                "heading": "Club House",
                "type": "gallery",
                "content": "Builtup Area – 8276 sft. Clubhouse – 4 floors. Gallery filenames supplied: dev, club3, club1. Exact public image URLs were not available in the supplied content.",
                "items": ["dev", "club3", "club1"],
            },
            {
                "heading": "Approvals",
                "type": "text",
                "content": (
                    "Approval details displayed in the image supplied by the user: "
                    "TG RERA Registration: P02200007731; HMDA approved project; "
                    "Layout Permit Number: 000482/LO/HMDA/0106/MED/2023. "
                    "These are transcribed from the supplied image and are not "
                    "represented as independently verified."
                ),
            },
            {
                "heading": "Master Plan Layout",
                "type": "image_text",
                "content": (
                    "Master layout PDF: https://eternalinfra.com/wp-content/uploads/2025/07/Master-Layout-Cp.pdf\n"
                    "Layout image: https://eternalinfra.com/wp-content/uploads/2025/07/layout-new.jpg"
                ),
                "image_url": "https://eternalinfra.com/wp-content/uploads/2025/07/layout-new.jpg",
            },
            {
                "heading": "Videos",
                "type": "gallery",
                "content": "Videos section listed on the source project page. Individual video URLs were not supplied or reliably extractable.",
            },
        ],
    },
    {
        "slug": "eternal-green-valley",
        "title": "Eternal Green Valley",
        "category": "Open Plots",
        "location": "Subhanpur, Maheswaram, Rangareddy, Telangana",
        "short_description": "Open Plots For Sale @ Subhanpur, Maheswaram.",
        "description": (
            "HMDA layout in Subhanpur, Maheswaram, featuring plotted development "
            "with internal BT roads, underground drainage, water and electricity "
            "infrastructure, landscaped areas and community amenities."
        ),
        "featured_image_url": "https://eternalinfra.com/wp-content/uploads/2024/07/Plot-1.jpg",
        "sections": [
            {
                "heading": "Project Highlights",
                "type": "highlights",
                "items": [
                    "HMDA Layout",
                    "Grand Entrance Arch",
                    "All BT Roads",
                    "Ready to Construct House",
                    "Underground Drainage",
                    "Clear Title",
                    "Overhead Water Tank",
                    "Electricity with Street Lights",
                    "Avenue Plantation with Landscaped Garden",
                    "Children’s Park",
                    "Water Harvesting Pits",
                    "Pollution Free Area",
                    "5 Years Maintenance",
                ],
            },
            {
                "heading": "Location Highlights",
                "type": "highlights",
                "items": [
                    "5 Mins. Drive to Electronic City (Maheshwaram)",
                    "10 Mins. Drive to Bangalore Highway",
                    "10 Mins. Drive to ORR",
                    "10 Mins. Drive to Peddagolkonda (Exit No-15)",
                    "15 Mins. Drive to International Airport",
                    "Near to My Homes Smart City",
                    "FAB City, Apparel Park",
                    "Aero Space SEZ (Adibatla)",
                    "Timmapur Railway Station",
                    "Surrounded by Residential Gated Community Villa Projects",
                ],
            },
            {
                "heading": "Location Map",
                "type": "image_text",
                "content": (
                    "Map image: https://eternalinfra.com/wp-content/uploads/2024/07/location-map.jpg\n"
                    "Google Maps embed URL: https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d21571.36900615489!2d78.33515516774754!3d17.106111325619025!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3bcbb74fbba2dae1%3A0x8292457b129ec724!2sRajRudra%20Developers%20ETERNAL%20GREEN%20VALLEY!5e0!3m2!1sen!2sin!4v1721214704925!5m2!1sen!2sin"
                ),
                "image_url": "https://eternalinfra.com/wp-content/uploads/2024/07/location-map.jpg",
            },
            {
                "heading": "Download Brochure",
                "type": "text",
                "content": (
                    "Brochure PDF: https://eternalinfra.com/wp-content/uploads/2024/07/EG-Brochure.pdf\n"
                    "The live page links to this two-page PDF. It shows the proposed HMDA layout at Sy. Nos. 212, 213, 214 & 215/P, Subhanpur Village, Maheshwaram Mandal, Ranga Reddy District, and layout permit No. 000087/LO/plg/HMDA/2022."
                ),
            },
            {
                "heading": "Additional Project Documents",
                "type": "text",
                "content": (
                    "The page contains one visible brochure link. Two additional PDF URLs "
                    "were mentioned during content collection but were not identified on "
                    "the accessible live page; add them here when supplied."
                ),
            },
        ],
    },
    {
        "slug": "eternal-city-warangal",
        "title": "Eternal City",
        "category": "Villa Plots",
        "location": "Warangal, Telangana",
        "short_description": "Premium Villa Plots @ Warangal",
        "description": (
            "Exclusive 4 BHK Premium Villa Township with thoughtfully designed villas, "
            "landscaped surroundings, clubhouse and community amenities in Warangal."
        ),
        "featured_image_url": "https://eternalinfra.com/wp-content/uploads/2025/11/Eternal-City-.jpg",
        "sections": [
            {
                "heading": "Project Highlights",
                "type": "highlights",
                "items": [
                    "Exclusive 4 BHK Premium Villa Township",
                    "Thoughtfully Designed Villas",
                    "Landscaped Surroundings & Green Spaces",
                    "State-of-the-Art Clubhouse",
                    "Swimming Pool, Fully Equipped Gym & Party Lounge",
                    "Guest Rooms & Banquet Hall",
                    "Strategic Location in Warangal",
                    "Close Proximity to Warangal Airport (Upcoming), IT Tower (Cyient), Railway & Bus Connectivity",
                    "Developed by Eternal Homes Infra & Realty",
                    "Children’s Park",
                    "Pollution Free Area",
                ],
            },
            {
                "heading": "East Facing Villa",
                "type": "gallery",
                "content": "Image gallery only. The live page provides an East Facing Villa image.",
                "image_url": "https://eternalinfra.com/wp-content/uploads/2025/11/a2s-1-1.jpg",
            },
            {
                "heading": "West Facing Villa",
                "type": "gallery",
                "content": "Image gallery only. The live page provides a West Facing Villa image.",
            },
            {
                "heading": "Club House",
                "type": "gallery",
                "content": "Image gallery only. The live page provides a Club House image.",
            },
            {
                "heading": "Location Highlights - Travel & Connectivity",
                "type": "highlights",
                "items": [
                    "D Convention – 1 Min",
                    "Hanumakonda Bus Stand – 5 Min",
                    "Kazipet Railway Station – 12 Min",
                    "Khammam Highway – 10 Min",
                    "Warangal Airport (Upcoming) – 15 Min",
                    "IT Tower (Cyient) – 20 Min",
                    "Coach Factory – 10 Min",
                    "Police Headquarters – 15 Min",
                    "Manoor Police Battalion – 20 Min",
                    "Adalath Junction – 5 Min",
                    "Adalath Court – 5 Min",
                ],
            },
            {
                "heading": "Location Highlights - Healthcare Access",
                "type": "highlights",
                "items": [
                    "Medicover Hospital – 2 Min",
                    "MGM Hospital – 10 Min",
                    "New Govt. Super Specialty Hospital – 10 Min",
                ],
            },
            {
                "heading": "Location Highlights - Education Hub",
                "type": "highlights",
                "items": [
                    "Warangal Public School – 5 Min",
                    "Greenwood High School – 5 Min",
                    "Birla Open Minds School – 10 Min",
                    "JSM High School – 10 Min",
                    "KU University – 15 Min",
                    "NIT Warangal – 10 Min",
                    "SR University – 25 Min",
                    "Tallapadmava College – 10 Min",
                    "Ganapa Engineering College – 10 Min",
                ],
            },
            {
                "heading": "Location Map",
                "type": "image_text",
                "content": "Location map image: https://eternalinfra.com/wp-content/uploads/2025/11/a2s-1-1.jpg",
                "image_url": "https://eternalinfra.com/wp-content/uploads/2025/11/a2s-1-1.jpg",
            },
            {
                "heading": "Download Brochure",
                "type": "text",
                "content": "Brochure PDF: https://eternalinfra.com/wp-content/uploads/2025/12/Eternal-City-07102025-2-1.pdf",
            },
        ],
    },
    {
        "slug": "eternal-homes-mokila",
        "title": "Eternal Homes Mokila",
        "category": "Premium Villas",
        "location": "Mokila, Hyderabad, Telangana",
        "short_description": "Premium Villas @ Mokila, Hyderabad",
        "description": (
            "Premium 4 BHK luxury villas in Mokila, Hyderabad, combining elegant "
            "architecture, modern amenities and eco-friendly living."
        ),
        "featured_image_url": "https://eternalinfra.com/wp-content/uploads/2025/11/CITY.jpg",
        "sections": [
            {
                "heading": "Project Highlights",
                "type": "highlights",
                "content": (
                    "The brochure further specifies 30 custom-built 4 BHK villas "
                    "across 3 acres, with 300 sq. yds. plot area and 4,000 sft. "
                    "built-up area per villa. The brochure states handover as June 2027. "
                    "A 10,000 sqft clubhouse is described with swimming pool, gym, "
                    "cafeteria, kids' area and party hall."
                ),
                "items": [
                    "Premium 4 BHK Luxury Villas",
                    "100 Ft Grand Entrance Road",
                    "Eco-Friendly & Pollution-Free",
                    "Well-Ventilated Villa Design",
                    "Premium Construction Quality",
                    "Pneumatic Water Supply System",
                    "24/7 CCTV Security & 100% Power Backup",
                    "Luxury Clubhouse",
                    "30 custom-built villas",
                    "3 Acres",
                    "300 Sq. Yds plot area per villa",
                    "4000 SFT built-up area per villa",
                    "10000 SFT clubhouse",
                    "Handover: June 2027 (as stated in the brochure)",
                ],
            },
            {
                "heading": "Location Highlights - Connectivity & IT Hubs",
                "type": "highlights",
                "items": [
                    "ORR Exit 2 – 5-15 mins",
                    "Gachibowli / Financial District – 20-25 mins",
                    "Wipro, Microsoft, Cognizant – 30 mins",
                    "Neopolis / Kokapet / Tellapur – 20-25 mins",
                    "TSPA & Narsingi Junction – 20-25 mins",
                ],
            },
            {
                "heading": "Location Highlights - Education",
                "type": "highlights",
                "items": [
                    "Indus International School – 10 mins",
                    "ICFAI University – 10 mins",
                    "DAV School – 15 mins",
                    "MGIT, CBIT, ISB, IIT, HCU – 20–25 mins",
                ],
            },
            {
                "heading": "Location Highlights - Healthcare",
                "type": "highlights",
                "items": [
                    "Megha Hospital – 5 mins",
                    "AIG, Rainbow, Continental, Star Hospitals – 25-30 mins",
                ],
            },
            {
                "heading": "Project Image",
                "type": "image_text",
                "content": "Project image: https://eternalinfra.com/wp-content/uploads/2025/11/ChatGPT-Image-Nov-5-2025-06_05_11-PM.png",
                "image_url": "https://eternalinfra.com/wp-content/uploads/2025/11/ChatGPT-Image-Nov-5-2025-06_05_11-PM.png",
            },
            {
                "heading": "Location Map",
                "type": "image_text",
                "content": (
                    "Location image: https://eternalinfra.com/wp-content/uploads/2025/11/Gemini_Generated_Image_mlgef8mlgef8mlge.png\n"
                    "Google Maps embed: https://maps.google.com/maps?q=Eternal%20Homes%20-%20Project%20%7C%20Mokila&t=m&z=10&output=embed&iwloc=near"
                ),
                "image_url": "https://eternalinfra.com/wp-content/uploads/2025/11/Gemini_Generated_Image_mlgef8mlgef8mlge.png",
            },
            {
                "heading": "Download Brochure",
                "type": "text",
                "content": (
                    "Brochure PDF: https://eternalinfra.com/wp-content/uploads/2025/11/Eternal-Homes-Mokila-1.pdf\n"
                    "Brochure source details: 30 villas, 3 acres, 300 Sq. Yds plot area, "
                    "4000 SFT built-up area, Mokila, Hyderabad; brochure states handover June 2027."
                ),
            },
        ],
    },
]


class Command(BaseCommand):
    help = "Populate Eternal Homes Infra & Realty project pages."

    def add_arguments(self, parser):
        parser.add_argument(
            "--no-download-images",
            action="store_true",
            help="Do not download remote images into MEDIA_ROOT.",
        )

    def download_image(self, url, field_file, filename_prefix):
        if not url or field_file:
            return False

        try:
            response = requests.get(
                url,
                timeout=25,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            response.raise_for_status()

            parsed = urlparse(url)
            original_name = os.path.basename(parsed.path) or f"{filename_prefix}.jpg"
            content_type = response.headers.get("Content-Type", "")
            ext = mimetypes.guess_extension(content_type.split(";")[0].strip()) if content_type else None
            if ext and not original_name.lower().endswith(ext):
                original_name = f"{filename_prefix}{ext}"

            field_file.save(original_name, ContentFile(response.content), save=False)
            return True
        except Exception as exc:
            self.stdout.write(
                self.style.WARNING(f"Image download failed: {url} ({exc})")
            )
            return False

    def sync_items(self, section, items):
        desired_titles = set()

        for order, item in enumerate(items, start=1):
            if isinstance(item, str):
                title, description = item, ""
            else:
                title = item["title"]
                description = item.get("description", "")

            desired_titles.add(title)
            ProjectSectionItem.objects.update_or_create(
                section=section,
                title=title,
                defaults={
                    "description": description,
                    "display_order": order,
                    "is_active": True,
                },
            )

        # Remove stale items only within this exact section so reruns mirror source data.
        section.items.exclude(title__in=desired_titles).delete()

    @transaction.atomic
    def handle(self, *args, **options):
        if not Company.objects.filter(slug=COMPANY_SLUG).exists():
            company = Company.objects.create(
                name=COMPANY_NAME,
                slug=COMPANY_SLUG,
                description=(
                    "Eternal Homes Infra & Realty is a real estate and construction "
                    "company offering residential property and development solutions."
                ),
                is_active=True,
            )
        else:
            company = Company.objects.get(slug=COMPANY_SLUG)
            company.name = COMPANY_NAME
            company.is_active = True
            company.save()

        total_sections = 0

        for project_order, data in enumerate(PROJECTS, start=1):
            project, _ = Project.objects.get_or_create(
                company=company,
                slug=data["slug"],
                defaults={
                    "title": data["title"],
                    "short_description": data["short_description"],
                    "description": data["description"],
                    "location": data["location"],
                    "is_published": True,
                    "display_order": project_order,
                },
            )

            project.title = data["title"]
            project.short_description = data["short_description"]
            project.description = data["description"]
            project.location = data["location"]
            project.client_name = data["category"]
            project.display_order = project_order
            project.is_published = True
            project.is_featured = project_order == 1

            if not options["no_download_images"]:
                featured_url = data.get("featured_image_url")
                if featured_url and not project.featured_image:
                    self.download_image(
                        featured_url,
                        project.featured_image,
                        f"{data['slug']}-featured",
                    )

            project.save()

            for section_order, section_data in enumerate(data["sections"], start=1):
                section, _ = ProjectSection.objects.get_or_create(
                    project=project,
                    heading=section_data["heading"],
                    defaults={
                        "section_type": section_data.get("type", "text"),
                        "content": section_data.get("content", ""),
                        "layout_style": "full",
                        "display_order": section_order,
                        "is_active": True,
                    },
                )

                section.section_type = section_data.get("type", "text")
                section.content = section_data.get("content", "")
                section.display_order = section_order
                section.is_active = True

                if not options["no_download_images"]:
                    image_url = section_data.get("image_url")
                    if image_url and not section.image:
                        self.download_image(
                            image_url,
                            section.image,
                            f"{data['slug']}-{slugify(section_data['heading'])}",
                        )

                section.save()

                if section_data.get("items") is not None:
                    self.sync_items(section, section_data["items"])

                total_sections += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"Populated: {data['title']} ({data['category']})"
                )
            )

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                f"Done. {len(PROJECTS)} projects and {total_sections} project sections processed."
            )
        )
        self.stdout.write(
            self.style.WARNING(
                "Note: ProjectGalleryImage is not populated because the source did not "
                "expose exact image URLs for every gallery image. The East/West/Club "
                "House gallery names are retained as section items instead."
            )
        )
        self.stdout.write(
            self.style.WARNING(
                "PDF and Google Maps URLs are stored in ProjectSection.content. "
                "Your project detail template should render these URLs as links/embeds."
            )
        )
