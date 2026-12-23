
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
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


BASE = "https://eternalpacetech.com/wp-content/uploads/"

CATEGORY_IMAGE = BASE + "2025/06/tech_shape_1.webp"


def download_image(field, url):
    """Download an external image into an ImageField if not already stored."""
    if not url:
        return False

    if field and field.name:
        return False

    try:
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urlopen(request, timeout=25) as response:
            content = response.read()

        filename = PurePosixPath(url.split("?")[0]).name
        field.save(filename, ContentFile(content), save=False)
        return True

    except (HTTPError, URLError, TimeoutError, ValueError) as exc:
        print(f"  Image download failed: {url} ({exc})")
        return False


def section(service, section_type, heading="", content="",
            image_url="", layout="full", order=0, subheading=""):
    """Create or update a section and download its image when supplied."""
    obj = ServiceSection.objects.filter(
        service=service,
        section_type=section_type,
        heading=heading,
    ).first()

    if obj is None:
        obj = ServiceSection(service=service)

    obj.section_type = section_type
    obj.heading = heading
    obj.subheading = subheading
    obj.content = content
    obj.layout_style = layout
    obj.display_order = order
    obj.is_active = True

    if image_url and (not obj.image or not obj.image.name):
        download_image(obj.image, image_url)

    obj.save()
    return obj


def add_items(parent_section, items):
    """Synchronize section items by title."""
    existing_titles = []

    for index, item in enumerate(items, start=1):
        title = item[0]
        description = item[1] if len(item) > 1 else ""
        icon = item[2] if len(item) > 2 else ""

        existing_titles.append(title)

        obj, _ = ServiceSectionItem.objects.update_or_create(
            section=parent_section,
            title=title,
            defaults={
                "description": description,
                "icon": icon,
                "display_order": index,
                "is_active": True,
            },
        )

    # Remove outdated items belonging to this section.
    parent_section.items.exclude(title__in=existing_titles).delete()


def service_data(category, title, slug, card_image, hero_image,
                 paragraphs, sections, order, short=""):
    return {
        "category": category,
        "title": title,
        "slug": slug,
        "card_image": card_image,
        "hero_image": hero_image,
        "paragraphs": paragraphs,
        "sections": sections,
        "order": order,
        "short": short,
    }


SERVICES = [
    # ==========================================================
    # IT STAFFING
    # ==========================================================

    service_data(
        "IT Staffing",
        "Permanent Placement",
        "permanent-placement",
        BASE + "2024/10/permanent.jpg",
        BASE + "2024/10/permanent-staffing-1.jpg",
        [
            "At Eternal Pace Technology PVT LTD, we specialize in helping organizations find the perfect long-term fit for their teams through our Permanent Placement services. We understand that building a strong, committed workforce is crucial to your company’s success, which is why we focus on sourcing and placing highly skilled professionals who align with your organization’s goals and culture. Our approach goes beyond simply filling a position; we aim to ensure that every candidate is a strategic asset to your business.",
            "Our dedicated recruitment team leverages industry expertise and an extensive network to identify top talent across various IT roles. We take the time to understand your unique hiring needs, carefully vet each candidate, and present only the most qualified individuals for consideration.",
        ],
        [
            ("why_choose", "Why Choose Our Services", [
                ("Tailored Recruitment Strategies", ""),
                ("Extensive Talent Network", ""),
                ("Cultural Fit Assessment", ""),
                ("Comprehensive Screening Process", ""),
            ]),
            ("benefits", "Benefits of Our Permanent Placement", [
                ("Reduced Turnover Rates", "By finding candidates who are both skilled and aligned with your company’s culture, we help reduce turnover, ensuring a more stable workforce."),
                ("Time and Cost Efficiency", "Our streamlined recruitment process saves you time and resources by efficiently identifying the right candidates."),
                ("Improved Workforce Productivity", "Permanent placements contribute to team continuity, fostering a more productive and motivated work environment."),
                ("Access to Industry Expertise", "Our specialized focus on IT staffing allows us to understand the nuances of your technical requirements, ensuring that candidates are fully equipped."),
            ]),
        ],
        1,
    ),

    service_data(
        "IT Staffing",
        "Freelance / Contract Placement",
        "freelance-contract-placement",
        BASE + "2024/10/freelance.jpg",
        BASE + "2024/10/freelance-1.jpg",
        [
            "Our team takes the time to understand your unique staffing requirements and sources candidates with the technical skills and industry experience to match. By leveraging our extensive database and thorough vetting process, we quickly connect you with professionals who are ready to contribute from day one, without the long-term commitment of permanent employment.",
            "Eternal Pace Technology PVT LTD offers dynamic Freelance and Contract Placement services designed to provide your business with the flexibility to adapt to changing project demands. Whether you require short-term expertise for a specific task or long-term support for ongoing projects, we have a vast network of highly skilled IT professionals ready to step in. Our contract staffing solutions allow you to scale your workforce efficiently, ensuring that you have the right talent exactly when you need it.",
        ],
        [
            ("benefits", "Key Benefits", [
                ("Rapid Talent Acquisition", ""),
                ("Cost Efficiency", ""),
                ("Flexibility", ""),
                ("Access to Specialized Skills", ""),
            ]),
            ("features", "Additional Advantages", [
                ("Immediate Availability", "Our contract professionals are often available to start immediately, enabling faster onboarding and swift project initiation."),
                ("Tailored Staffing Solutions", "We customize our approach to fit your project duration, budget, and technical needs, ensuring a perfect match between contractor and company."),
                ("Minimal Training Time", "With pre-vetted, experienced professionals, minimal training is required, allowing you to integrate contractors into your team seamlessly."),
                ("Reduced Long-Term Risk", "Freelancers and contractors offer the opportunity to test a candidate's suitability before committing to permanent placement, reducing long-term risk."),
            ]),
        ],
        2,
    ),

    service_data(
        "IT Staffing",
        "Temporary IT Personnel",
        "temporary-it-personnel",
        BASE + "2024/10/temporary-2.jpg",
        BASE + "2024/10/temporary-1.jpg",
        [
            "Eternal Pace Technology PVT LTD specializes in providing temporary IT personnel to meet your organization’s short-term staffing needs. In today’s dynamic business environment, flexibility is key, and our temporary staffing solutions allow you to scale your workforce according to project demands without the long-term commitment. Whether you require additional support for a specific project or need to cover staff absences, we connect you with qualified IT professionals who can seamlessly integrate into your team and contribute from day one.",
            "Our extensive database of temporary IT talent includes skilled professionals across various domains, ensuring that you find the right fit for your specific requirements. With our rigorous selection process and focus on quality, you can trust that our temporary personnel will bring the necessary expertise and adaptability to help your organization thrive in a competitive landscape.",
        ],
        [
            ("benefits", "Key Benefits", [
                ("Rapid Deployment", ""),
                ("Cost-Effective Solutions", ""),
                ("Scalability", ""),
                ("Expertise on Demand", ""),
            ]),
            ("features", "Additional Support Services", [
                ("Onboarding Assistance", "We ensure that all temporary personnel receive the necessary training and resources to acclimate quickly to your organizational culture and processes."),
                ("Performance Monitoring", "Our team continuously monitors the performance of temporary staff to ensure they meet your expectations and contribute effectively to your projects."),
                ("Flexibility in Contracts", "We offer customizable contracts that allow you to adjust the duration and terms of temporary placements according to your evolving needs."),
                ("Post-Placement Support", "Our commitment extends beyond placement; we provide ongoing support to both clients and personnel, ensuring smooth collaboration and satisfaction."),
            ]),
        ],
        3,
    ),

    service_data(
        "IT Staffing",
        "Project Based Staffing",
        "project-based-staffing",
        BASE + "2024/10/project.jpg",
        BASE + "2024/10/project-based-1.jpg",
        [
            "At Eternal Pace Technology PVT LTD, we specialize in delivering flexible and efficient project-based staffing solutions tailored to meet your unique business needs. Whether you’re embarking on a short-term project or require specific IT expertise for a critical initiative, we provide the right talent at the right time. Our team understands the importance of agility in today’s fast-paced IT environment, and we work diligently to match your projects with qualified professionals who can drive success from day one.",
            "By offering scalable staffing options, we allow you to ramp up or down based on project demands, ensuring cost efficiency without compromising on quality. With our project-based staffing services, you can focus on delivering results while we handle the sourcing, vetting, and management of top-tier IT talent.",
        ],
        [
            ("features", "Key Features", [
                ("Customized Talent Solutions", ""),
                ("Rapid Deployment", ""),
                ("Expert IT Professionals", ""),
                ("Cost-Efficient Staffing", ""),
            ]),
            ("why_choose", "Why Choose Our Project-Based Staffing", [
                ("Scalable Workforce Solutions", "As your project grows or scales down, we adjust the team size accordingly, providing flexibility and cost control throughout the project lifecycle."),
                ("Technical Expertise", "We ensure that each professional assigned to your project is highly specialized in the required technology or domain."),
                ("Project Accountability", "We manage the staffing process end-to-end, allowing you to focus on project outcomes while we ensure the right personnel are in place."),
                ("Ongoing Support", "Throughout the duration of your project, we provide continuous support and performance monitoring, ensuring that the team meets your expectations."),
            ]),
        ],
        4,
    ),

    service_data(
        "IT Staffing",
        "Vendor Management",
        "vendor-management",
        BASE + "2024/10/vendor.jpg",
        BASE + "2024/10/vendor-management-1.jpg",
        [
            "Eternal Pace Technology PVT LTD recognizes that effective vendor management is crucial for optimizing your IT staffing processes. Our vendor management services streamline your hiring operations, ensuring that you have access to the best talent while maintaining quality and compliance. We take a proactive approach to managing your vendor relationships, allowing you to focus on your core business while we handle the complexities of staffing procurement.",
            "By leveraging our extensive network and expertise, we facilitate efficient communication and collaboration between your organization and multiple staffing vendors. Our comprehensive vendor management strategy not only improves efficiency but also drives better outcomes by ensuring that all vendors align with your organizational goals and standards.",
        ],
        [
            ("benefits", "Key Benefits", [
                ("Centralized Management", ""),
                ("Performance Monitoring", ""),
                ("Cost Optimization", ""),
                ("Compliance Assurance", ""),
            ]),
            ("features", "Additional Vendor Management Services", [
                ("Contract Management", "We oversee vendor contracts, ensuring that terms and conditions are met and renegotiated when necessary to adapt to changing business needs."),
                ("Risk Assessment", "Our team conducts thorough risk assessments of vendors to identify potential issues that could impact your staffing and project timelines."),
                ("Onboarding Support", "We facilitate the onboarding process for vendors, ensuring a seamless transition and integration into your organization's culture and practices."),
                ("Feedback and Improvement", "We actively seek feedback from your team regarding vendor performance and use this information to implement continuous improvement."),
            ]),
        ],
        5,
    ),

    # ==========================================================
    # SPECIALIZED STAFFING
    # ==========================================================

    service_data(
        "Specialized Staffing",
        "Technical Recruitment",
        "technical-recruitment",
        BASE + "2024/10/tech-1.jpg",
        BASE + "2024/10/technical-1.jpg",
        [
            "At Eternal Pace Technology PVT LTD, we specialize in technical recruitment to help your organization find the right talent in a fast-evolving IT landscape. Our approach focuses on understanding your specific needs and aligning them with the skills and expertise required for your projects. With a keen eye for detail, we identify candidates who not only possess the necessary technical qualifications but also fit well with your company culture. Our extensive network and advanced recruitment strategies allow us to connect you with top-tier professionals across various technical domains.",
            "In an industry where technological advancements occur at lightning speed, it’s essential to have the right team in place. Our dedicated recruitment team uses industry-leading methodologies to source, screen, and select candidates for a wide range of technical roles, ensuring you have access to the best talent available.",
        ],
        [
            ("process", "Our Recruitment Process Includes", [
                ("Customized Job Descriptions", ""),
                ("Proactive Sourcing Strategies", ""),
                ("Comprehensive Skills Assessments", ""),
                ("Behavioral Interview Techniques", ""),
            ]),
            ("features", "Specialized Recruitment Areas", [
                ("Software Development", "Identifying and placing skilled developers proficient in various programming languages and frameworks to drive your projects forward."),
                ("Infrastructure Engineering", "Sourcing talented engineers with expertise in systems administration, network design, and cloud computing to support your IT infrastructure."),
                ("Cybersecurity Experts", "Recruiting professionals who specialize in safeguarding your organization against cyber threats and ensuring data security compliance."),
                ("Data Science and Analytics", "Connecting you with data scientists and analysts who can leverage big data to inform strategic business decisions and enhance performance."),
            ]),
        ],
        1,
    ),

    service_data(
        "Specialized Staffing",
        "IT Leadership Placement",
        "it-leadership-placement",
        BASE + "2024/10/finance.jpg",
        BASE + "2024/10/It-Leadership-1.jpg",
        [
            "At Eternal Pace Technology PVT LTD, we specialize in placing top-tier IT leadership talent that can drive your organization’s technology strategy and foster innovation. Whether you need a Chief Information Officer (CIO), Chief Technology Officer (CTO), or other senior IT leaders, our tailored recruitment solutions ensure you find the right executive to guide your team through complex technological challenges. We focus on connecting companies with visionary leaders who bring a blend of technical expertise and business acumen, helping organizations remain competitive in today’s fast-evolving digital landscape.",
            "Our extensive network and in-depth industry knowledge allow us to identify IT leaders with proven track records of success. From developing technology roadmaps to implementing digital transformation strategies, the professionals we place are equipped to lead with insight and foresight.",
        ],
        [
            ("features", "Key Features", [
                ("Executive-Level Expertise", ""),
                ("Strategic Technology Vision", ""),
                ("Leadership in Digital Transformation", ""),
                ("Cross-Industry Knowledge", ""),
            ]),
            ("why_choose", "Why Choose Us", [
                ("Proven Track Record", "We have a history of placing successful IT executives in top companies, ensuring leadership that delivers tangible results."),
                ("Hands-On Evaluation", "Every candidate undergoes a rigorous screening process that includes interviews, background checks, and skill assessments tailored to leadership roles."),
                ("Ongoing Support", "We provide post-placement support, ensuring a smooth transition for the newly appointed leader and offering assistance to address any challenges that may arise."),
                ("Confidential Search Process", "We understand the sensitive nature of executive recruitment and ensure that your leadership search is conducted with the utmost confidentiality."),
            ]),
        ],
        2,
    ),

    # ==========================================================
    # ADDITIONAL SERVICES
    # ==========================================================

    service_data(
        "Additional Services",
        "Background Checks and Screening",
        "background-checks-and-screening",
        BASE + "2024/10/bckground-check.jpg",
        BASE + "2024/10/background-screening-1.jpg",
        [
            "At Eternal Pace Technology, we understand the importance of hiring reliable and trustworthy candidates, especially in today’s competitive IT landscape. Our comprehensive background checks and screening services help ensure that your organization hires only the most qualified and credible professionals. From verifying qualifications to conducting criminal record checks, our thorough screening process protects your company from risks associated with bad hires, safeguarding your reputation and work environment.",
            "Our team of experts utilizes advanced screening tools and methodologies to assess every candidate’s background meticulously. We cover every detail, from employment history verification to professional certifications, ensuring that each candidate meets the highest standards of honesty and competency.",
        ],
        [
            ("features", "Our Background Checks Include", [
                ("Criminal History Verification", ""),
                ("Employment Verification", ""),
                ("Educational Credential Verification", ""),
                ("Reference Checks", ""),
            ]),
            ("benefits", "Additional Screening Services", [
                ("Identity Verification", "Confirming that the candidate’s identity matches their provided documentation to prevent fraud and identity theft."),
                ("Drug Screening", "Ensuring that candidates are free from substance abuse, promoting a safe and healthy workplace."),
                ("Global Sanctions Screening", "Verifying that candidates are not listed on any global watchlists or sanctions databases, critical for maintaining compliance in regulated industries."),
                ("Social Media Screening", "Reviewing candidates’ social media profiles for any inappropriate or harmful content that could reflect poorly on your company."),
            ]),
        ],
        1,
        short="Comprehensive candidate background checks and screening services.",
    ),

    service_data(
        "Additional Services",
        "Skills Assessment and Testing",
        "skills-assessment-and-testing",
        BASE + "2024/10/testing.jpg",
        BASE + "2024/10/Skill-Assessment-1.jpg",
        [
            "At Eternal Pace Technology PVT LTD, we recognize that technical skills are vital for the success of your IT projects. Our skills assessment and testing services provide a reliable way to evaluate candidates’ abilities in various technical domains, ensuring that you select individuals who meet your organization’s specific needs. By utilizing cutting-edge assessment tools and tailored testing methods, we help you identify the right talent equipped with the necessary skills to excel in their roles.",
            "Our comprehensive approach goes beyond traditional interviews, offering an in-depth analysis of candidates’ competencies. This rigorous evaluation process not only enhances your hiring accuracy but also boosts team productivity by ensuring you have the right people in place from day one.",
        ],
        [
            ("features", "Our Skills Assessment Includes", [
                ("Customized Technical Tests", ""),
                ("Coding Challenges", ""),
                ("Soft Skills Evaluation", ""),
                ("Behavioral Assessments", ""),
            ]),
            ("why_choose", "Why Choose Our Skills Testing", [
                ("Enhanced Hiring Precision", "Our thorough assessments increase your confidence in selecting candidates with the right skills, reducing the risk of bad hires."),
                ("Faster Onboarding", "With accurately assessed skills, new hires can be integrated into your projects more quickly and efficiently, enhancing overall productivity."),
                ("Ongoing Skill Development", "We provide feedback from assessments that can inform your candidates about areas for improvement, contributing to their professional growth."),
                ("Industry-Relevant Testing", "Our assessments are designed to reflect current industry standards and practices, ensuring that candidates are equipped to meet your organization’s demands."),
            ]),
        ],
        2,
    ),

    service_data(
        "Additional Services",
        "Employee Onboarding",
        "employee-onboarding",
        BASE + "2024/10/onboarding.jpg",
        BASE + "2024/10/Employee-Onboarding-1.jpg",
        [
            "At Eternal Pace Technology PVT LTD, we recognize that successful onboarding sets the foundation for long-term employee engagement and productivity. Our employee onboarding services are designed to seamlessly integrate new hires into your organization, ensuring they feel welcomed, prepared, and aligned with your company culture. We guide your new team members through every step of the onboarding process, from paperwork completion to role-specific training, helping them transition smoothly into their positions.",
            "With our streamlined approach, your organization can focus on its core business while we handle the details. By partnering with us, you’ll experience reduced time-to-productivity, higher employee satisfaction, and improved retention rates as your new hires become quickly immersed in their roles and responsibilities.",
        ],
        [
            ("features", "Employee Onboarding Services", [
                ("Compliance Training", ""),
                ("Performance Tracking", ""),
                ("Team Integration", ""),
                ("Ongoing Support", ""),
            ]),
            ("process", "Our Onboarding Process Includes", [
                ("Document Management", "We handle all the necessary paperwork, ensuring compliance with legal and organizational requirements while reducing administrative burdens."),
                ("New Hire Orientation", "We provide a comprehensive introduction to your company’s culture, values, and operational practices, so new employees feel confident and informed."),
                ("IT Setup and Access", "Ensuring that new hires have access to the required tools, software, and technology from day one, so they can hit the ground running."),
                ("Training and Development", "We offer tailored training sessions to help employees acquire the skills needed for their specific roles, ensuring they are fully equipped to contribute."),
                ("Mentorship and Support", "Assigning mentors or supervisors to guide new employees through their first weeks, providing support, and answering questions as they settle in."),
            ]),
        ],
        3,
    ),

    service_data(
        "Additional Services",
        "Payroll Management",
        "payroll-management",
        BASE + "2024/10/payroll.jpg",
        BASE + "2024/10/Payroll-1.jpg",
        [
            "Eternal Pace Technology PVT LTD offers seamless payroll management solutions designed to handle the complexities of IT staffing. Managing payroll for IT personnel can be a time-consuming and challenging task, especially when dealing with contract, freelance, and temporary workers. Our payroll services streamline this process, allowing you to focus on your core business operations while we manage the financial and compliance aspects of your workforce.",
            "We ensure that every employee, from permanent placements to project-based staff, is paid accurately and on time, eliminating the risk of payroll errors. With a robust system and a dedicated team of payroll professionals, we handle everything from tax calculations to compliance, ensuring peace of mind for your HR and finance teams.",
        ],
        [
            ("features", "Key Features", [
                ("Accurate Salary Processing", ""),
                ("Tax Calculations and Deductions", ""),
                ("Leave and Attendance Management", ""),
                ("Customized Payroll Reporting", ""),
            ]),
            ("benefits", "Additional Payroll Management Solutions", [
                ("Compliance with Local Labor Laws", "Our team ensures that your payroll practices comply with all local and national labor laws, minimizing legal risks and penalties."),
                ("Multi-State Payroll Processing", "We handle payroll for employees located in different states or regions, ensuring compliance with varying local tax and employment regulations."),
                ("Contractor and Freelance Payroll", "Simplify the payment process for freelancers and contractors by managing their payroll, taxes, and payment schedules efficiently."),
                ("Employee Benefits and Deductions", "We manage contributions to employee benefits like health insurance, retirement plans, and other deductions, ensuring comprehensive payroll services."),
            ]),
        ],
        4,
    ),

    service_data(
        "Additional Services",
        "Compliance Management",
        "compliance-management",
        BASE + "2024/10/compliance.jpg",
        BASE + "2024/10/Compliance-1.jpg",
        [
            "In today’s ever-evolving regulatory landscape, ensuring your IT staffing practices meet all legal and industry standards is crucial. Eternal Pace Technology PVT LTD offers comprehensive compliance management services to help your organization stay in full compliance with applicable labor laws, industry regulations, and company policies. We handle the complexities of compliance, so you can focus on your core business without worrying about potential risks.",
            "Our compliance management solutions are designed to protect your business from penalties and ensure that your staffing processes are efficient, transparent, and fully compliant. Whether you’re managing permanent placements, contract roles, or project-based staffing, we ensure that your organization adheres to the latest legal requirements.",
        ],
        [
            ("features", "Key Compliance Services", [
                ("Labor Law Compliance", ""),
                ("Tax and Payroll Compliance", ""),
                ("Workplace Safety Compliance", ""),
                ("Data Protection Compliance", ""),
            ]),
            ("benefits", "Additional Compliance Support", [
                ("Audit Preparation", "We help you prepare for audits by ensuring your documentation and procedures are always up to date and meet regulatory requirements."),
                ("Policy Implementation", "We assist with implementing compliance-related policies that align with current labor regulations and industry standards."),
                ("Ongoing Monitoring", "Our team continuously monitors compliance requirements to ensure your organization stays ahead of regulatory changes."),
                ("Training and Awareness", "We provide compliance training to your staff, helping them understand and implement best practices in legal and regulatory adherence."),
            ]),
        ],
        5,
    ),
]


class Command(BaseCommand):
    help = "Populate Eternalpace Technologies company, services and service sections."

    @transaction.atomic
    def handle(self, *args, **options):
        company, _ = Company.objects.update_or_create(
            slug="eternalpace-technologies",
            defaults={
                "name": "Eternalpace Technologies",
                "description": (
                    "Eternal Pace Technology provides IT staffing, "
                    "specialized recruitment and workforce support services."
                ),
                "is_active": True,
            },
        )

        self.stdout.write(self.style.SUCCESS(
            f"Company ready: {company.name}"
        ))

        category_definitions = [
            {
                "title": "IT Staffing",
                "slug": "it-staffing",
                "order": 1,
            },
            {
                "title": "Specialized Staffing",
                "slug": "specialized-staffing",
                "order": 2,
            },
            {
                "title": "Additional Services",
                "slug": "additional-services",
                "order": 3,
            },
        ]

        categories = {}

        for data in category_definitions:
            category, _ = ServiceCategory.objects.update_or_create(
                company=company,
                slug=data["slug"],
                defaults={
                    "title": data["title"],
                    "description": "",
                    "display_order": data["order"],
                    "is_active": True,
                },
            )

            if not category.image or not category.image.name:
                download_image(category.image, CATEGORY_IMAGE)
                category.save(update_fields=["image"])

            categories[data["title"]] = category

            self.stdout.write(
                f"Category ready: {category.title}"
            )

        for data in SERVICES:
            category = categories[data["category"]]
            full_description = "\n\n".join(data["paragraphs"])

            service, _ = Service.objects.update_or_create(
                company=company,
                slug=data["slug"],
                defaults={
                    "category": category,
                    "title": data["title"],
                    "short_description": (
                        data["short"] or data["paragraphs"][0][:300]
                    ),
                    "description": full_description,
                    "display_order": data["order"],
                    "is_featured": False,
                    "is_active": True,
                    "seo_title": data["title"] + " | Eternal Pace Technology",
                    "seo_description": data["paragraphs"][0][:300],
                },
            )

            # Download the service card image.
            if not service.image or not service.image.name:
                download_image(service.image, data["card_image"])
                service.save(update_fields=["image"])

            # Hero section.
            section(
                service=service,
                section_type="hero",
                heading=data["title"],
                content="",
                image_url=data["hero_image"],
                layout="full",
                order=1,
            )

            # Introduction section.
            section(
                service=service,
                section_type="intro",
                heading=data["title"] + " Services",
                content="\n\n".join(data["paragraphs"]),
                layout="full",
                order=2,
            )

            # Supporting sections and their items.
            for index, section_data in enumerate(
                data["sections"], start=3
            ):
                section_type, heading, items = section_data

                section_obj = section(
                    service=service,
                    section_type=section_type,
                    heading=heading,
                    content="",
                    layout=(
                        "grid"
                        if section_type in ("features", "benefits")
                        else "list"
                    ),
                    order=index,
                )

                add_items(section_obj, items)

            self.stdout.write(self.style.SUCCESS(
                f"Service populated: {service.title}"
            ))

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS(
            "Eternal Pace Tech population completed successfully."
        ))
        self.stdout.write(
            f"Company: {Company.objects.filter(pk=company.pk).count()}"
        )
        self.stdout.write(
            f"Categories: {ServiceCategory.objects.filter(company=company).count()}"
        )
        self.stdout.write(
            f"Services: {Service.objects.filter(company=company).count()}"
        )
        self.stdout.write(
            f"Sections: {ServiceSection.objects.filter(service__company=company).count()}"
        )
        self.stdout.write(
            f"Section items: {ServiceSectionItem.objects.filter(section__service__company=company).count()}"
        )
