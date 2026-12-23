
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class EternalGroupSitemap(Sitemap):
    protocol = "https"
    changefreq = "weekly"
    priority = 0.8

    # Public pages only
    pages = [
        "home",
        "about",
        "eternal_digi_about",
        "eternal_pace_tech_about",
        "eternal_infra_about",
        "service_index",
        "project_index",
        "industry_list",
        "careers",
        "blog_list",
        "contact",
        "privacy_policy",
        "terms_conditions",
        "cookie_policy",
        "disclaimer",
        "refund_policy",
        "faqs",
        "sitemap",
    ]

    def items(self):
        return self.pages

    def location(self, item):
        return reverse(f"main:{item}")

    def priority(self, item):
        priorities = {
            "home": 1.0,
            "about": 0.9,
            "service_index": 0.9,
            "project_index": 0.8,
            "contact": 0.9,
            "careers": 0.8,
            "blog_list": 0.8,
            "eternal_digi_about": 0.7,
            "eternal_pace_tech_about": 0.7,
            "eternal_infra_about": 0.7,
        }
        return priorities.get(item, 0.5)

    def changefreq(self, item):
        frequencies = {
            "home": "weekly",
            "about": "monthly",
            "service_index": "monthly",
            "project_index": "weekly",
            "blog_list": "daily",
            "careers": "weekly",
            "contact": "yearly",
            "privacy_policy": "yearly",
            "terms_conditions": "yearly",
            "cookie_policy": "yearly",
            "disclaimer": "yearly",
            "refund_policy": "yearly",
            "faqs": "monthly",
            "sitemap": "monthly",
        }
        return frequencies.get(item, "monthly")
