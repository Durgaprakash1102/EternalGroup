
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from website.models import Company, ServiceCategory, Service


# ---------------------------------------------------------
# SOURCE DATA
# category = navigation group
# service = individual page
# children = submenu links inside a service page
# ---------------------------------------------------------

DATA = [
    {
        "name": "Eternal Digi",
        "slug": "eternal-digi",
        "description": (
            "Eternal Digi is a professional Digital Marketing company. "
            "The company also provides Graphic Designing and Website "
            "Designing services, with experience in Political promotions, "
            "Real Estate promotions and Restaurant promotions."
        ),
        "categories": [
            {
                "title": "Digital Marketing Services",
                "slug": "digital-marketing-services",
                "order": 1,
                "services": [
                    {
                        "title": "Digital Marketing Services",
                        "slug": "digital-marketing",
                        "order": 1,
                        "description": (
                            "Digital marketing is the best method to promote "
                            "your business online and get good branding and "
                            "leads. We use both organic and sponsored "
                            "promotions to make your business visible for "
                            "online customers and can get quality business."
                        ),
                        "children": [
                            {
                                "title": "Website Optimization",
                                "description": (
                                    "Optimising a website will result in fast "
                                    "loading, good user engagement and useful "
                                    "for best SEO results."
                                ),
                            },
                            {
                                "title": "Google Business Profile",
                                "description": (
                                    "Registering your business in Google Maps "
                                    "will increase the local audience and "
                                    "helps people to reach your business."
                                ),
                            },
                            {
                                "title": "Search Engine Optimization",
                                "description": (
                                    "Presenting your website on the first page "
                                    "of Google for better visibility and traffic."
                                ),
                            },
                            {
                                "title": "Bulk Whatsapp / SMS / Email",
                                "description": (
                                    "Reach your customers through WhatsApp, "
                                    "SMS or email marketing directly."
                                ),
                            },
                            {
                                "title": "Google Search Ads",
                                "description": (
                                    "Reach the target audience in less time "
                                    "through the Google search engine."
                                ),
                            },
                            {
                                "title": "Google Display Ads",
                                "description": (
                                    "Promote your business on relevant "
                                    "websites, mobile apps and YouTube channels."
                                ),
                            },
                            {
                                "title": "Youtube Ads",
                                "description": (
                                    "Advertising your business with videos "
                                    "on YouTube."
                                ),
                            },
                            {
                                "title": "Youtube Channel",
                                "description": (
                                    "Presenting your business information "
                                    "through YouTube."
                                ),
                            },
                            {
                                "title": "Facebook Promotions",
                                "description": (
                                    "Reach more target audiences through "
                                    "Facebook promotions."
                                ),
                            },
                            {
                                "title": "Instagram Promotions",
                                "description": (
                                    "Reach target audiences through Instagram "
                                    "interactions and branding."
                                ),
                            },
                            {
                                "title": "Twitter Promotions",
                                "description": (
                                    "Promote business information and branding "
                                    "through Twitter."
                                ),
                            },
                            {
                                "title": "LinkedIn Promotions",
                                "description": (
                                    "Reach quality audiences for IT and "
                                    "Non-IT businesses."
                                ),
                            },
                        ],
                    },
                    {
                        "title": "Real Estate Promotions",
                        "slug": "real-estate-promotions",
                        "order": 2,
                        "description": (
                            "Digital marketing has taken an important role "
                            "in promoting real estate properties. Real estate "
                            "promotions include websites, landing pages, "
                            "social media marketing and paid advertisements."
                        ),
                        "children": [
                            {
                                "title": "Google Search Ads",
                                "description": (
                                    "Reach target audiences through Google "
                                    "search advertising."
                                ),
                            },
                            {
                                "title": "Google Display Ads",
                                "description": (
                                    "Promote real estate businesses on "
                                    "websites, apps and YouTube channels."
                                ),
                            },
                            {
                                "title": "Youtube Ads",
                                "description": (
                                    "Advertise real estate businesses using "
                                    "YouTube videos."
                                ),
                            },
                            {
                                "title": "Mobile App Ads",
                                "description": (
                                    "Reach target audiences while they "
                                    "are using mobile applications."
                                ),
                            },
                            {
                                "title": "Remarketing Ads",
                                "description": (
                                    "Reach people who have already interacted "
                                    "with your business."
                                ),
                            },
                            {
                                "title": "Facebook Ads",
                                "description": (
                                    "Reach target audiences through Facebook Ads."
                                ),
                            },
                            {
                                "title": "Instagram Ads",
                                "description": (
                                    "Reach target audiences through Instagram Ads."
                                ),
                            },
                            {
                                "title": "CRM Integration",
                                "description": (
                                    "CRM integration helps control lead leakage "
                                    "and improve conversion possibilities."
                                ),
                            },
                            {
                                "title": "Quality Website",
                                "description": "",
                            },
                            {
                                "title": "Branding",
                                "description": "",
                            },
                            {
                                "title": "SEO",
                                "description": "",
                            },
                            {
                                "title": "Lead Generation",
                                "description": "",
                            },
                        ],
                    },
                    {
                        "title": "Restaurants Promotions",
                        "slug": "restaurants-promotions",
                        "order": 3,
                        "description": (
                            "An efficient social media marketing strategy "
                            "for restaurants can influence website visitors "
                            "and the number of people visiting the restaurant."
                        ),
                        "children": [
                            {
                                "title": "Facebook Posts",
                                "description": (
                                    "Reach more audiences with the help "
                                    "of Facebook posts and groups."
                                ),
                            },
                            {
                                "title": "Instagram Posts",
                                "description": (
                                    "Reach young target audiences through "
                                    "Instagram interactions and branding."
                                ),
                            },
                            {
                                "title": "Youtube Videos",
                                "description": (
                                    "Promote your business with videos "
                                    "on YouTube."
                                ),
                            },
                            {
                                "title": "SEO Services",
                                "description": (
                                    "Improve website visibility and traffic "
                                    "through search engine optimization."
                                ),
                            },
                            {
                                "title": "Google Ads",
                                "description": (
                                    "Reach target audiences through Google Ads."
                                ),
                            },
                            {
                                "title": "Facebook Ads",
                                "description": (
                                    "Reach target audiences through Facebook Ads."
                                ),
                            },
                            {
                                "title": "Instagram Ads",
                                "description": (
                                    "Reach target audiences through Instagram Ads."
                                ),
                            },
                            {
                                "title": "Remarketing Ads",
                                "description": (
                                    "Reach people who have already interacted "
                                    "with your business."
                                ),
                            },
                        ],
                    },
                    {
                        "title": "Political Promotions",
                        "slug": "political-promotions",
                        "order": 4,
                        "description": (
                            "Eternal Digi assists political leaders and parties "
                            "in boosting online credibility and trust through "
                            "online and offline political advertising."
                        ),
                        "children": [
                            {"title": "Facebook Posts/Ads"},
                            {"title": "Instagram Posts/Ads"},
                            {"title": "Twitter Posts/Ads"},
                            {"title": "Youtube Videos"},
                            {"title": "Community Reach"},
                            {"title": "Social Media Likes / Followers"},
                            {"title": "Website"},
                            {"title": "Content Marketing"},
                            {"title": "SWOT Analysis"},
                            {"title": "Google Ads"},
                            {"title": "Youtube Ads"},
                            {"title": "Bulk Whatsapp / Voice Calls"},
                            {"title": "Facebook Campaigns"},
                            {"title": "Twitter Campaigns"},
                            {"title": "YouTube Campaigns"},
                            {"title": "Instagram Campaigns"},
                            {"title": "Global Visibility through Web Page Creation"},
                            {"title": "Candidate Portfolio Website"},
                            {"title": "Missed Call Number Integration"},
                            {"title": "Voter App Design & Development"},
                            {"title": "WhatsApp Integration"},
                            {"title": "Voice Call Integration"},
                            {"title": "SMS Integration"},
                            {"title": "Voter Slip Printing"},
                            {"title": "Booth Management"},
                            {"title": "Opinion Poll through SMS and Voice Calls"},
                            {"title": "Direct Door to Door Surveys"},
                            {"title": "Mobile Number Updating"},
                            {"title": "Constituency Profiling"},
                            {"title": "Age Wise Reports"},
                            {"title": "Caste Wise Reports"},
                            {"title": "Party Wise Reports"},
                            {"title": "Booth Analytics"},
                            {"title": "Duplicate or Dead Voter Reports"},
                            {"title": "Media & YouTube Management"},
                            {"title": "News Channel Digital Platforms"},
                            {"title": "Digital Platform Strategies"},
                            {"title": "Digital Interviews"},
                            {"title": "Social Media Visibility"},
                            {"title": "Website Content"},
                            {"title": "Instagram & Facebook Shorts"},
                            {"title": "Photoshoot"},
                            {"title": "Documentary"},
                            {"title": "Brochures, Stickers, Posters and Campaign Material"},
                            {"title": "Volunteer Network and Forming Committee"},
                            {"title": "Campaign Strategy and Management"},
                            {"title": "Call Center"},
                            {"title": "Permissions – Vehicles and Campaign"},
                            {"title": "Affidavit"},
                            {"title": "Accounting and Legal"},
                            {"title": "Food Management"},
                            {"title": "Election Agent Form Management"},
                            {"title": "Surveys"},
                            {"title": "Election War Room"},
                            {"title": "Live Broadcasting"},
                            {"title": "Messages Services"},
                            {"title": "Events Design And Management"},
                            {"title": "Political Material"},
                            {"title": "Voters Research"},
                            {"title": "Campaign Office"},
                            {"title": "Manifesto"},
                            {"title": "Voter List In Excel Sheet"},
                            {"title": "Campaign Design And Execution"},
                            {"title": "Mass Outreach Media"},
                            {"title": "Mobile Connect Programs"},
                            {"title": "Bulk Whatsapp and Bulk Voice Call"},
                        ],
                    },
                    {
                        "title": "AEO Services",
                        "slug": "aeo-services",
                        "order": 5,
                        "description": (
                            "Answer Engine Optimization helps content appear "
                            "in AI-generated answers beyond traditional "
                            "search rankings."
                        ),
                        "children": [
                            {"title": "Question-Based Keyword Research"},
                            {"title": "Answer-Focused Content Marketing"},
                            {"title": "SEO + AEO Optimization"},
                            {"title": "FAQ Marketing"},
                            {"title": "Local AEO"},
                            {"title": "Content & Topic Clusters"},
                            {"title": "Social Media Content"},
                            {"title": "AI Visibility"},
                        ],
                    },
                    {
                        "title": "AIO Services",
                        "slug": "aio-services",
                        "order": 6,
                        "description": (
                            "AI Optimization updates web content and digital "
                            "structures so AI search tools and language models "
                            "can read, summarize and cite a brand."
                        ),
                        "children": [
                            {"title": "AI Search Optimization"},
                            {"title": "AI-Optimized Content"},
                            {"title": "Brand & Entity Optimization"},
                            {"title": "Conversational Search"},
                            {"title": "AI Optimization"},
                            {"title": "Digital PR & Authority"},
                            {"title": "AI Reputation Management"},
                            {"title": "AI Visibility Monitoring"},
                        ],
                    },
                    {
                        "title": "YouTube SEO Services",
                        "slug": "youtube-seo-services",
                        "order": 7,
                        "description": "",
                        "children": [],
                    },
                ],
            },
            {
                "title": "Website Designing",
                "slug": "website-designing",
                "order": 2,
                "services": [
                    {
                        "title": "Website Designing",
                        "slug": "website-designing",
                        "order": 1,
                        "description": (
                            "Website is the face of any business. Appropriate "
                            "designing makes it easy for customers to understand "
                            "the business offerings. Eternal Digi uses WordPress "
                            "CMS to build websites for easier maintenance."
                        ),
                        "children": [
                            {"title": "Company Websites"},
                            {"title": "News Websites"},
                            {"title": "Online Educational Portals"},
                            {"title": "Listing Websites"},
                            {"title": "Directory Websites"},
                            {"title": "E-Commerce Websites"},
                            {"title": "Job Portals"},
                            {"title": "Landing Pages"},
                        ],
                    },
                ],
            },
            {
                "title": "Graphic Designing",
                "slug": "graphic-designing",
                "order": 3,
                "services": [
                    {
                        "title": "Graphic Designing",
                        "slug": "graphic-designing",
                        "order": 1,
                        "description": (
                            "Graphic designing services help explain products "
                            "and services through websites and social media. "
                            "Eternal Digi focuses on customized images and "
                            "quality design output."
                        ),
                        "children": [
                            {
                                "title": "Logo Designing",
                                "description": (
                                    "Logo is the brand identification of any "
                                    "business. We create customized logos."
                                ),
                            },
                            {
                                "title": "Website Banners",
                                "description": (
                                    "Website banners will talk about your "
                                    "business. We design banners effectively."
                                ),
                            },
                            {
                                "title": "Brochure Design",
                                "description": (
                                    "Brochures present consolidated information "
                                    "about your business."
                                ),
                            },
                            {
                                "title": "Flyers Designing",
                                "description": (
                                    "Flyers provide information or offers "
                                    "about your company, product or service."
                                ),
                            },
                            {
                                "title": "Social Media Posts",
                                "description": (
                                    "Social media posts communicate your "
                                    "happenings and offers to target audiences."
                                ),
                            },
                            {
                                "title": "Posters Designing",
                                "description": (
                                    "Posters communicate your company branding."
                                ),
                            },
                            {
                                "title": "Business Cards Designing",
                                "description": (
                                    "Business cards help people communicate "
                                    "with you effectively."
                                ),
                            },
                            {
                                "title": "Restaurant Menu",
                                "description": (
                                    "Menu design is important for restaurant "
                                    "businesses."
                                ),
                            },
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------
    # ETERNALPACE TECHNOLOGIES
    # -----------------------------------------------------

    {
        "name": "Eternalpace Technologies",
        "slug": "eternalpace-technologies",
        "description": (
            "Eternalpace Technologies Private Limited provides IT staffing, "
            "specialized recruitment and workforce support services."
        ),
        "categories": [
            {
                "title": "IT Staffing",
                "slug": "it-staffing",
                "order": 1,
                "services": [
                    {
                        "title": "IT Staffing",
                        "slug": "it-staffing",
                        "order": 1,
                        "children": [
                            {"title": "Permanent Placement"},
                            {"title": "Freelance / Contract Placement"},
                            {"title": "Temporary IT Personnel"},
                            {"title": "Project Based Staffing"},
                            {"title": "Vendor Management"},
                        ],
                    },
                ],
            },
            {
                "title": "Specialized Staffing",
                "slug": "specialized-staffing",
                "order": 2,
                "services": [
                    {
                        "title": "Specialized Staffing",
                        "slug": "specialized-staffing",
                        "order": 1,
                        "children": [
                            {"title": "Technical Recruitment"},
                            {"title": "IT Leadership Placement"},
                        ],
                    },
                ],
            },
            {
                "title": "Additional Services",
                "slug": "additional-services",
                "order": 3,
                "services": [
                    {
                        "title": "Additional Services",
                        "slug": "additional-services",
                        "order": 1,
                        "children": [
                            {"title": "Background Checks and Screening"},
                            {"title": "Skills Assessment and Testing"},
                            {"title": "Employee Onboarding"},
                            {"title": "Payroll Management"},
                            {"title": "Compliance Management"},
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------
    # ETERNAL INFRA
    # Categories are confirmed by the supplied screenshot.
    # Sub-services are deliberately not invented.
    # -----------------------------------------------------

    {
        "name": "Eternal Infra",
        "slug": "eternal-infra",
        "description": "",
        "categories": [
            {
                "title": "Real Estate Services",
                "slug": "real-estate-services",
                "order": 1,
                "services": [
                    {
                        "title": "Real Estate Services",
                        "slug": "real-estate-services",
                        "order": 1,
                        "children": [],
                    },
                ],
            },
            {
                "title": "Construction & Development",
                "slug": "construction-development",
                "order": 2,
                "services": [
                    {
                        "title": "Construction & Development",
                        "slug": "construction-development",
                        "order": 1,
                        "children": [],
                    },
                ],
            },
            {
                "title": "Consultation Services",
                "slug": "consultation-services",
                "order": 3,
                "services": [
                    {
                        "title": "Consultation Services",
                        "slug": "consultation-services",
                        "order": 1,
                        "children": [],
                    },
                ],
            },
        ],
    },
]


class Command(BaseCommand):
    help = (
        "Import Eternal Digi, Eternal Infra and Eternalpace "
        "companies, categories and service hierarchy."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Delete the three company records and import them again.",
        )

    @transaction.atomic
    def handle(self, *args, **options):

        company_slugs = [
            item["slug"] for item in DATA
        ]

        if options["clear"]:
            Company.objects.filter(
                slug__in=company_slugs
            ).delete()

            self.stdout.write(
                self.style.WARNING(
                    "Existing company records and related data deleted."
                )
            )

        counts = {
            "companies": 0,
            "categories": 0,
            "services": 0,
            "children": 0,
        }

        for company_data in DATA:

            company, _ = Company.objects.update_or_create(
                slug=company_data["slug"],
                defaults={
                    "name": company_data["name"],
                    "description": company_data.get("description", ""),
                    "is_active": True,
                },
            )

            counts["companies"] += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"\nCompany: {company.name}"
                )
            )

            for category_data in company_data["categories"]:

                category, _ = ServiceCategory.objects.update_or_create(
                    company=company,
                    slug=category_data["slug"],
                    defaults={
                        "title": category_data["title"],
                        "description": category_data.get(
                            "description", ""
                        ),
                        "display_order": category_data["order"],
                        "is_active": True,
                    },
                )

                counts["categories"] += 1

                self.stdout.write(
                    f"  Category: {category.title}"
                )

                for service_data in category_data.get("services", []):

                    service, _ = Service.objects.update_or_create(
                        company=company,
                        slug=service_data["slug"],
                        defaults={
                            "category": category,
                            "title": service_data["title"],
                            "short_description": service_data.get(
                                "description", ""
                            ),
                            "description": service_data.get(
                                "description", ""
                            ),
                            "parent_service": None,
                            "display_order": service_data["order"],
                            "is_active": True,
                            "is_featured": True,
                        },
                    )

                    counts["services"] += 1

                    self.stdout.write(
                        f"    Page: {service.title}"
                    )

                    for index, child_data in enumerate(
                        service_data.get("children", []),
                        start=1,
                    ):

                        child_title = child_data["title"]

                        # Prefix child slug with parent slug.
                        # This prevents duplicate slugs such as SEO
                        # under different parent service pages.
                        child_slug = (
                            f"{service.slug}-{slugify(child_title)}"
                        )

                        child, _ = Service.objects.update_or_create(
                            company=company,
                            slug=child_slug,
                            defaults={
                                "category": category,
                                "title": child_title,
                                "short_description": child_data.get(
                                    "description", ""
                                ),
                                "description": child_data.get(
                                    "description", ""
                                ),
                                "parent_service": service,
                                "display_order": index,
                                "is_active": True,
                                "is_featured": False,
                            },
                        )

                        counts["children"] += 1

                        self.stdout.write(
                            f"      - {child.title}"
                        )

        self.stdout.write("\n")
        self.stdout.write(
            self.style.SUCCESS(
                "Eternal Group service import completed."
            )
        )

        for label, value in counts.items():
            self.stdout.write(f"{label.title()}: {value}")
