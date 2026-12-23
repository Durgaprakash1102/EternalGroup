
from django.core.management.base import BaseCommand
from django.db import transaction

from website.models import (
    Company,
    ServiceCategory,
    Service,
    ServiceSection,
    ServiceSectionItem,
)


class Command(BaseCommand):
    help = "Populate Eternal Digi company, categories, services and service content."

    # ---------------------------------------------------------
    # COMPANY
    # ---------------------------------------------------------

    COMPANY = {
        "name": "Eternal Digi",
        "slug": "eternal-digi",
        "description": (
            "Eternal Digi provides digital marketing, website designing "
            "and graphic designing services to help businesses strengthen "
            "their online presence and grow."
        ),
        "is_active": True,
    }

    # ---------------------------------------------------------
    # CATEGORY AND SERVICE DATA
    # ---------------------------------------------------------

    CATEGORIES = [
        {
            "title": "Digital Marketing Services",
            "slug": "digital-marketing-services",
            "description": (
                "Digital marketing services to improve online visibility, "
                "brand awareness, audience engagement and business growth."
            ),
            "order": 1,
            "services": [
                {
                    "title": "Digital Marketing Services",
                    "slug": "digital-marketing-services",
                    "short": (
                        "Promote your business online through SEO, social "
                        "media marketing, paid advertising and digital strategies."
                    ),
                    "description": (
                        "Digital marketing promotes businesses online, "
                        "improves branding and generates leads through organic "
                        "and sponsored promotions. It helps businesses increase "
                        "engagement, understand customer behaviour and measure "
                        "marketing performance."
                    ),
                    "seo_title": "Digital Marketing Services | Eternal Digi",
                    "seo_description": (
                        "Grow your business with digital marketing services "
                        "including SEO, Google Ads, social media promotions "
                        "and lead generation."
                    ),
                    "order": 1,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "How to Choose the Right Digital Marketing Agency For Your Business",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "Digital Marketing Services",
                            "content": (
                                "Digital marketing promotes businesses online, "
                                "improves branding and generates leads through "
                                "organic and sponsored promotions.\n\n"
                                "It increases customer engagement and helps "
                                "businesses understand their audience through "
                                "search patterns, interests and demographics.\n\n"
                                "Web analytics and performance reports help "
                                "measure campaigns, plan future strategies "
                                "and identify areas for improvement.\n\n"
                                "Digital marketing provides trackable and "
                                "measurable outcomes, helping businesses "
                                "understand website performance, brand "
                                "visibility and retargeting opportunities."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "Techniques We Use to Promote Your Business",
                            "layout": "grid",
                            "items": [
                                ("Website Optimization", "Optimising websites for fast loading, good user engagement and better SEO results.", "globe"),
                                ("Google Business Profile", "Registering a business on Google Maps helps local audiences discover and reach the business.", "map-pin"),
                                ("Search Engine Optimization", "Improve website visibility and search traffic through search engine optimization.", "search"),
                                ("Bulk WhatsApp / SMS / Email", "Reach customers through WhatsApp, SMS and email communication.", "message-circle"),
                                ("Google Search Ads", "Promote business offerings through Google search advertising.", "search"),
                                ("Google Display Ads", "Increase brand visibility through display advertising placements.", "monitor"),
                                ("YouTube Ads", "Promote video content and business offerings through YouTube advertising.", "youtube"),
                                ("YouTube Channel", "Build and maintain a YouTube channel to showcase business content.", "video"),
                                ("Facebook Promotions", "Reach relevant audiences through Facebook promotions and advertising.", "facebook"),
                                ("Instagram Promotions", "Reach audiences through Instagram content, interactions and branding.", "instagram"),
                                ("Twitter Promotions", "Use Twitter for business visibility, branding and information sharing.", "twitter"),
                                ("LinkedIn Promotions", "Promote professional services and business offerings through LinkedIn.", "linkedin"),
                            ],
                        },
                        {
                            "type": "benefits",
                            "heading": "How Digital Marketing Services Are Useful for Your Business?",
                            "layout": "list",
                            "items": [
                                ("Analysis and Reporting", "Proper analysis and report generation using relevant marketing tools."),
                                ("Audience Targeting", "Industry-specific audience targeting based on business requirements."),
                                ("Quality Leads", "Generate relevant leads with a better possibility of conversion."),
                                ("Wider Reach", "Reach local and international audiences and explore global markets."),
                                ("Local Search Visibility", "Improve local search presence and website visibility through SEO."),
                            ],
                        },
                        {
                            "type": "cta",
                            "heading": "Do You Want to Grow and Scale Your Business?",
                            "content": "Please send us your details and business requirements to receive a better quote for digital marketing and web designing services.",
                            "subheading": "Get Free Quote",
                        },
                    ],
                },
                {
                    "title": "Real Estate Promotions",
                    "slug": "real-estate-promotions",
                    "short": "Digital marketing and lead generation services for real estate businesses.",
                    "description": (
                        "Digital marketing plays an important role in real estate "
                        "property promotions. We help real estate businesses "
                        "develop websites and landing pages, build online branding, "
                        "run digital campaigns and generate enquiries."
                    ),
                    "seo_title": "Digital Marketing Agency for Real Estate | Eternal Digi",
                    "seo_description": "Real estate digital marketing, property promotions, Google Ads, social media campaigns and lead generation.",
                    "order": 2,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "A Complete Guide to Digital Marketing for Real Estate Business",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "Digital Marketing for Real Estate",
                            "content": (
                                "Digital marketing has an important role in real "
                                "estate property promotions. Businesses need to "
                                "adapt to digital promotion trends to connect "
                                "with interested audiences.\n\n"
                                "We work on websites and landing pages with "
                                "appropriate content, plans and approval information. "
                                "Our services include social media strategies, "
                                "Google Search Ads, Display Ads and Video Ads.\n\n"
                                "Our teams support engagement and lead collection, "
                                "with enquiries forwarded to the real estate team. "
                                "We have in-house graphic design, web design, "
                                "social media marketing and Google Ads teams.\n\n"
                                "We use location-based strategies, demographic "
                                "campaign planning, competition analysis and "
                                "marketing strategies to support real estate "
                                "branding and lead generation."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "Digital Marketing Methods for Real Estate Promotions",
                            "layout": "grid",
                            "items": [
                                ("Google Search Ads", "Reach relevant audiences through Google search advertising.", "search"),
                                ("Google Display Ads", "Build brand visibility on relevant websites, mobile apps and YouTube channels.", "monitor"),
                                ("YouTube Ads", "Use video advertising to introduce properties and reach audiences.", "youtube"),
                                ("Mobile App Ads", "Promote business offerings through mobile application advertising.", "smartphone"),
                                ("Remarketing Ads", "Reconnect with people who have already interacted with your business, website or apps.", "repeat"),
                                ("Facebook Ads", "Reach relevant audiences through Facebook advertising campaigns.", "facebook"),
                                ("Instagram Ads", "Promote properties and real estate offerings through Instagram advertising.", "instagram"),
                                ("CRM Integration", "Organize enquiries and support lead follow-up to reduce lead leakage.", "database"),
                            ],
                        },
                        {
                            "type": "process",
                            "heading": "Our Real Estate Digital Marketing Process",
                            "items": [
                                ("Quality Website", "Build a website that presents property and business information."),
                                ("Branding", "Develop a consistent online brand presence."),
                                ("SEO", "Improve website search visibility."),
                                ("Google & Social Media Ads", "Promote relevant offerings through digital advertising."),
                                ("Lead Generation", "Collect enquiries for business follow-up."),
                            ],
                        },
                        {
                            "type": "benefits",
                            "heading": "Benefits of Digital Marketing for Real Estate",
                            "layout": "list",
                            "items": [
                                ("Brand Awareness", "Organic and paid advertisements help increase brand awareness."),
                                ("Quality Leads", "Reach relevant audiences to support enquiries and conversions."),
                                ("Cost Effective", "Digital campaigns can be more affordable than traditional marketing approaches."),
                                ("Audience Understanding", "Understand audience interests and browsing behaviour to plan campaigns."),
                                ("Location-Focused Strategies", "Use location-based strategies to reach relevant local and wider audiences."),
                                ("Campaign Analytics", "Measure organic and sponsored campaign performance."),
                                ("Audience Engagement", "Connect with interested audiences through advertisements and websites."),
                                ("Business Opportunities", "Generate relevant enquiries to support the sales process."),
                            ],
                        },
                        {
                            "type": "cta",
                            "heading": "Do You Want to Grow and Scale Your Business?",
                            "content": "Please send us your details and business requirements to receive a better quote for digital marketing and web designing services.",
                            "subheading": "Get Free Quote",
                        },
                    ],
                },
                {
                    "title": "Restaurants Promotions",
                    "slug": "restaurants-promotions",
                    "short": "Social media marketing and digital promotions for restaurants and cafes.",
                    "description": (
                        "Use digital marketing and social media to promote "
                        "restaurant offerings, share menus and specials, "
                        "communicate events and connect with customers."
                    ),
                    "seo_title": "Restaurant Digital Marketing Services | Eternal Digi",
                    "seo_description": "Restaurant promotions through social media marketing, SEO, Google Ads and digital content planning.",
                    "order": 3,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "Restaurant Digital Marketing and Promotions",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "Digital Marketing for Restaurants",
                            "content": (
                                "Food and drink content is popular on social media. "
                                "Restaurants and cafes can use digital platforms "
                                "to communicate their offerings and promote their "
                                "business.\n\n"
                                "Social media is an important part of restaurant "
                                "marketing. A planned social media strategy can "
                                "support website traffic and visits to physical "
                                "restaurant locations.\n\n"
                                "Social media content can include food photographs, "
                                "videos, offers, events, customer experiences and "
                                "restaurant updates."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "Digital Marketing Methods for Restaurant Promotions",
                            "layout": "grid",
                            "items": [
                                ("Facebook Posts", "Reach audiences through Facebook posts and relevant groups.", "facebook"),
                                ("Instagram Posts", "Reach audiences through Instagram content and visual promotions.", "instagram"),
                                ("YouTube Videos", "Promote restaurant offerings through video content.", "youtube"),
                                ("SEO Services", "Improve search visibility and website traffic through SEO.", "search"),
                                ("Google Ads", "Reach relevant audiences through Google advertising.", "megaphone"),
                                ("Facebook Ads", "Promote restaurant offerings through Facebook advertising.", "facebook"),
                                ("Instagram Ads", "Use Instagram advertising for audience reach and branding.", "instagram"),
                                ("Remarketing Ads", "Reconnect with people who have already interacted with your business or online content.", "repeat"),
                            ],
                        },
                        {
                            "type": "benefits",
                            "heading": "Benefits of Social Media Marketing",
                            "layout": "list",
                            "items": [
                                ("Audience Reach", "Social media platforms help restaurants communicate with a wider audience."),
                                ("Brand Awareness", "Consistent content helps customers become familiar with the restaurant."),
                                ("Customer Engagement", "Interact with customers through comments, messages and social content."),
                                ("Cost-Effective Promotions", "Plan promotional campaigns according to business requirements."),
                                ("Website Traffic", "Use social media content to direct interested audiences to your website."),
                            ],
                        },
                        {
                            "type": "features",
                            "heading": "Social Media Content Plan for Your Restaurant or Café",
                            "content": (
                                "Plan content through a social media calendar covering "
                                "events, deals, weekly offers and restaurant updates.\n\n"
                                "Menu Items and Specials: Share daily and seasonal "
                                "menus, new dishes, customer favourites, holiday "
                                "specials and coupons.\n\n"
                                "Events: Promote community gatherings, anniversaries "
                                "and fundraisers to generate interest.\n\n"
                                "User-Generated Content: Share customer photos, "
                                "videos and brand mentions with appropriate permission.\n\n"
                                "Photos and Videos: Showcase food, staff, the "
                                "workplace and behind-the-scenes activities.\n\n"
                                "Content Distribution: Balance promotional content, "
                                "relevant external information and direct audience "
                                "engagement. Review platform analytics to understand "
                                "suitable posting frequency and timing."
                            ),
                        },
                        {
                            "type": "cta",
                            "heading": "Do You Want to Grow and Scale Your Business?",
                            "content": "Please send us your details and business requirements to receive a better quote for digital marketing and web designing services.",
                            "subheading": "Get Free Quote",
                        },
                    ],
                },
                {
                    "title": "Political Promotions",
                    "slug": "political-promotions",
                    "short": "Digital presence, campaign communication and political media services.",
                    "description": (
                        "Digital services for political organizations and public "
                        "figures, including website development, social media "
                        "management, content production and campaign operations."
                    ),
                    "seo_title": "Political Digital Marketing Services | Eternal Digi",
                    "seo_description": "Political digital presence, media management, campaign websites and communication services.",
                    "order": 4,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "Political Digital Presence and Campaign Services",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "Political Digital Marketing",
                            "content": (
                                "Eternal Digi provides digital marketing and online "
                                "communication services for political organizations "
                                "and public figures.\n\n"
                                "Our services include website development, social "
                                "media content management, digital media coordination, "
                                "campaign materials and online reputation support.\n\n"
                                "We can help organize public-facing information, "
                                "publish updates and communicate publicly available "
                                "activities through digital platforms."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "Political Digital Marketing Services",
                            "layout": "grid",
                            "items": [
                                ("Facebook Content", "Create and manage public-facing Facebook updates and campaign information.", "facebook"),
                                ("Instagram Content", "Publish visual updates, announcements and public information.", "instagram"),
                                ("Twitter Content", "Share public announcements and information through Twitter.", "twitter"),
                                ("YouTube Videos", "Publish interviews, event videos and public information.", "youtube"),
                                ("Community Communication", "Organize general public communication and announcements.", "users"),
                                ("Social Media Management", "Manage public social media pages and content calendars.", "share-2"),
                                ("Website Development", "Develop websites for public information and organizational profiles.", "globe"),
                                ("Content Marketing", "Prepare informational content for websites and digital channels.", "file-text"),
                                ("Campaign Analysis", "Review campaign communication performance using aggregated information.", "chart-bar"),
                                ("Google Ads", "Manage compliant advertising for public information.", "megaphone"),
                                ("YouTube Ads", "Manage video advertising for public-facing information.", "youtube"),
                                ("Bulk Communication", "Coordinate consent-based WhatsApp, SMS and voice communication.", "message-circle"),
                            ],
                        },
                        {
                            "type": "features",
                            "heading": "Political Identity and Digital Presence",
                            "content": (
                                "Social Media Management: Manage Facebook, Twitter, "
                                "YouTube and Instagram pages with consistent public "
                                "information and updates.\n\n"
                                "Website and Search Presence: Create web pages "
                                "containing public profiles, organizational details, "
                                "announcements and contact information.\n\n"
                                "Communication Integration: Provide suitable "
                                "communication channels for people who choose "
                                "to receive updates."
                            ),
                        },
                        {
                            "type": "features",
                            "heading": "Missed Call Number Integration",
                            "content": (
                                "Objective: Provide a missed-call communication "
                                "option for people who voluntarily want to connect.\n\n"
                                "Data Management: Maintain contact information "
                                "responsibly and with appropriate consent.\n\n"
                                "Communication: Use permitted contact details for "
                                "requested updates and communication.\n\n"
                                "Reporting: Review aggregated engagement and "
                                "communication reports without profiling individuals "
                                "by political preference or sensitive characteristics."
                            ),
                        },
                        {
                            "type": "features",
                            "heading": "Voter App Design and Development",
                            "content": (
                                "App Design and Development: Build applications "
                                "for authorized election-related information and "
                                "administrative workflows.\n\n"
                                "Communication: Provide appropriate WhatsApp, "
                                "voice call, SMS and voter-slip information features.\n\n"
                                "Team Management: Support booth and field-team "
                                "administration.\n\n"
                                "Surveys: Support voluntary surveys and general "
                                "feedback collection with suitable privacy safeguards.\n\n"
                                "Reports: Provide aggregated operational reports "
                                "and constituency-level administrative summaries."
                            ),
                        },
                        {
                            "type": "features",
                            "heading": "Media and YouTube Management",
                            "content": (
                                "Coordinate public-facing media content, interviews, "
                                "video production, news-channel digital content and "
                                "short-form videos for social media platforms.\n\n"
                                "Media platforms listed in the original service "
                                "material include V6, NTV, TV5, TV9, 99 TV, T News, "
                                "BIG TV, I News, Suman TV, Tolivelugu, iDream, "
                                "MIC TV, Telugu One, Kaloji TV, New Waves, Qube TV, "
                                "RTV, Signature Studios, Great Telangana and "
                                "Andhra Prabha Digital. Listing does not imply "
                                "a partnership or endorsement."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "On-Ground Campaign Services",
                            "layout": "grid",
                            "items": [
                                ("Photoshoot", "Photography for public events and organizational activities.", "camera"),
                                ("Documentary", "Documentary and video production services.", "video"),
                                ("Campaign Material", "Design brochures, stickers, posters and other communication materials.", "file-image"),
                                ("Volunteer Coordination", "Administrative support for volunteer networks and committees.", "users"),
                                ("Campaign Management", "Support campaign planning and operational coordination.", "calendar"),
                                ("Call Centre", "Communication support and enquiry handling.", "headphones"),
                                ("Event Permissions", "Administrative coordination for required event and vehicle permissions.", "clipboard-check"),
                                ("Documentation Support", "Organize campaign-related documentation and administrative records.", "files"),
                            ],
                        },
                        {
                            "type": "features",
                            "heading": "Online and Offline Political Services",
                            "content": (
                                "Volunteer Network, Surveys, Election War Room, "
                                "Live Broadcasting, Message Services, Event Design "
                                "and Management, Political Material, Campaign Office, "
                                "Manifesto Design, Voter List Administration, "
                                "Campaign Design and Execution, Mass Outreach Media, "
                                "Mobile Connect Programs and consent-based bulk "
                                "communication services."
                            ),
                        },
                        {
                            "type": "cta",
                            "heading": "Need Digital Communication and Campaign Support?",
                            "content": "Share your organizational requirements with our team to discuss suitable digital, media and campaign support services.",
                            "subheading": "Get in Touch",
                        },
                    ],
                },
                {
                    "title": "AEO Services",
                    "slug": "aeo-services",
                    "short": "Answer Engine Optimization to improve content visibility in AI-powered answers.",
                    "description": (
                        "Answer Engine Optimization helps organize website content "
                        "so answer engines and AI-powered platforms can understand "
                        "and potentially reference relevant business information."
                    ),
                    "seo_title": "Answer Engine Optimization Services | Eternal Digi",
                    "seo_description": "Improve content structure and answer-engine visibility with AEO services from Eternal Digi.",
                    "order": 5,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "Get Your Brand Featured in AI-Powered Answers",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "What Is Answer Engine Optimization?",
                            "content": (
                                "Answer Engine Optimization builds on traditional "
                                "SEO and helps content become more understandable "
                                "for AI-generated answers and answer engines.\n\n"
                                "Eternal Digi organizes content using clear "
                                "structures, relevant entities and schema so "
                                "information is easier for AI systems to interpret.\n\n"
                                "Answer engines provide direct answers instead "
                                "of only presenting lists of websites. They use "
                                "language models, organized information and "
                                "relationships to assess relevance and trust."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "AEO Methods We Use",
                            "layout": "grid",
                            "items": [
                                ("Question-Based Keyword Research", "Identify audience questions, long-tail keywords and conversational search queries.", "search"),
                                ("Answer-Focused Content Marketing", "Create useful content that directly answers customer questions.", "file-text"),
                                ("SEO + AEO Optimization", "Combine traditional SEO practices with answer-focused content optimization.", "layers"),
                                ("FAQ Marketing", "Create useful FAQ content with clear and natural answers.", "help-circle"),
                                ("Local AEO", "Improve local business information, Google Business Profile details and location content.", "map-pin"),
                                ("Content and Topic Clusters", "Organize core topics and related supporting articles into meaningful content clusters.", "network"),
                                ("Social Media Content", "Repurpose frequently asked questions into social and video content.", "share-2"),
                                ("AI Visibility", "Monitor brand visibility for relevant questions and topics across answer platforms.", "eye"),
                            ],
                        },
                        {
                            "type": "benefits",
                            "heading": "Benefits of AEO Services",
                            "layout": "list",
                            "items": [
                                ("Voice Search and AI Visibility", "Prepare content for search, voice and AI-powered answer experiences."),
                                ("Stronger Brand Authority", "Publish accurate and relevant information through blogs, FAQs and guides."),
                                ("Measurable Results", "Use analytics and performance information to identify improvement opportunities."),
                                ("Better Audience Relevance", "Create content around audience needs, questions and search intent."),
                            ],
                        },
                        {
                            "type": "features",
                            "heading": "AEO vs SEO",
                            "content": (
                                "SEO: Focuses on website technical health, links, "
                                "search engine visibility and ranking.\n\n"
                                "AEO: Focuses on clear, direct and understandable "
                                "content that answer engines can interpret and "
                                "potentially use in generated answers.\n\n"
                                "Both approaches can work together. Traditional "
                                "SEO provides a strong foundation while AEO "
                                "emphasizes answer-focused information and "
                                "structured content."
                            ),
                        },
                        {
                            "type": "cta",
                            "heading": "Start Your AEO Journey with Eternal Digi",
                            "content": "Improve how your business information is structured and presented for AI-powered discovery and answer experiences.",
                            "subheading": "Get Free Quote",
                        },
                    ],
                },
                {
                    "title": "AIO Services",
                    "slug": "aio-services",
                    "short": "Artificial Intelligence Optimization for better digital experiences and AI visibility.",
                    "description": (
                        "Artificial Intelligence Optimization helps businesses "
                        "improve their digital content and experiences for AI-powered "
                        "search tools, language models and digital platforms."
                    ),
                    "seo_title": "Artificial Intelligence Optimization Services | Eternal Digi",
                    "seo_description": "Explore AI optimization services for content visibility, digital experiences and brand discovery.",
                    "order": 6,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "Artificial Intelligence Optimization",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "What Is Artificial Intelligence Optimization?",
                            "content": (
                                "Artificial Intelligence Optimization is the "
                                "practice of updating web content and digital "
                                "structures so AI search tools and language "
                                "models can read, summarize and potentially "
                                "reference business information.\n\n"
                                "Unlike traditional SEO, which focuses primarily "
                                "on search visibility and rankings, AIO also "
                                "considers how AI platforms interpret and represent "
                                "a business in generated answers.\n\n"
                                "AIO can also use artificial intelligence and "
                                "machine learning to improve, automate and "
                                "personalize digital experiences across websites, "
                                "applications and other channels.\n\n"
                                "Data and pattern analysis can help businesses "
                                "understand engagement, sales and customer "
                                "experience opportunities."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "AIO Methods We Use",
                            "layout": "grid",
                            "items": [
                                ("AI Search Optimization", "Improve website information and content for AI-powered search experiences.", "search"),
                                ("AI-Optimized Content", "Prepare clear and useful content that AI systems can understand.", "file-text"),
                                ("Brand and Entity Optimization", "Maintain consistent and accurate business and brand information.", "badge-check"),
                                ("Conversational Search", "Prepare content around natural questions and search intent.", "message-circle"),
                                ("AI Optimization", "Improve opportunities for relevant brand references in AI-generated answers.", "brain"),
                                ("Digital PR and Authority", "Build credibility through trusted publications and expert content.", "newspaper"),
                                ("AI Reputation Management", "Monitor how AI platforms describe business information.", "shield-check"),
                                ("AI Visibility Monitoring", "Track relevant mentions and visibility across AI-powered platforms.", "eye"),
                            ],
                        },
                        {
                            "type": "benefits",
                            "heading": "Benefits of AIO Services",
                            "layout": "list",
                            "items": [
                                ("Improved AI Search Visibility", "Improve the structure and clarity of business information for AI-powered discovery."),
                                ("Increased Brand Discovery", "Help audiences discover relevant brand information across digital platforms."),
                                ("Better Customer Experience", "Use data and optimization to improve digital interactions."),
                                ("Voice and Conversational Search", "Prepare information for conversational and voice-based search experiences."),
                                ("Future-Ready Digital Marketing", "Adapt digital content and experiences as AI-powered discovery evolves."),
                            ],
                        },
                        {
                            "type": "features",
                            "heading": "Key Components of AIO",
                            "items": [
                                ("Natural Language Processing", "Understand and process human language and conversational information."),
                                ("Machine Learning", "Use data patterns to improve digital processes and experiences."),
                                ("Predictive Modeling", "Analyze patterns and estimate potential outcomes to support decisions."),
                            ],
                        },
                        {
                            "type": "process",
                            "heading": "How AIO Works",
                            "items": [
                                ("Delivering Experiences That Feel Personal", "Use relevant information to improve digital experiences."),
                                ("Testing Ideas with Confidence", "Evaluate changes and learn from performance results."),
                                ("Guiding Users to What They Need", "Organize information to help visitors find relevant content."),
                                ("Rolling Out Changes Safely", "Introduce improvements with appropriate review and monitoring."),
                                ("Connecting on a Human Level", "Create helpful and understandable customer experiences."),
                                ("Building Faster with Generative AI", "Use generative AI tools to support content and workflow development."),
                            ],
                        },
                        {
                            "type": "cta",
                            "heading": "Ready to Move Forward?",
                            "subheading": "Let's Create Better Experiences Together",
                            "content": (
                                "AI optimization is not about being perfect. "
                                "It is about making steady improvements. Each "
                                "test, insight and tailored experience brings "
                                "you closer to what works. The tools are ready "
                                "to use, the data is available, and taking "
                                "action is the next step."
                            ),
                        },
                    ],
                },
                {
                    "title": "YouTube SEO Services",
                    "slug": "youtube-seo-services",
                    "short": "YouTube channel and video optimization to improve discoverability and audience engagement.",
                    "description": (
                        "YouTube SEO helps businesses improve the discoverability "
                        "of their videos and channels through keyword research, "
                        "video optimization, channel branding and performance analysis."
                    ),
                    "seo_title": "YouTube SEO Services | Eternal Digi",
                    "seo_description": "Grow your YouTube channel with keyword research, video SEO, thumbnail design and channel optimization.",
                    "order": 7,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "Grow Your YouTube Channel with Strategic Video SEO",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "YouTube SEO Services",
                            "content": (
                                "YouTube is a powerful platform for video marketing, "
                                "brand awareness and business communication. "
                                "Optimizing your YouTube channel and videos helps "
                                "your content become more discoverable by relevant "
                                "audiences.\n\n"
                                "At Eternal Digi, we use YouTube SEO techniques "
                                "to improve channel organization, video metadata "
                                "and content discoverability. From keyword research "
                                "and video optimization to channel management and "
                                "performance analysis, we help businesses build "
                                "a stronger YouTube presence.\n\n"
                                "Our approach focuses on optimized video content "
                                "that communicates your business offerings and "
                                "encourages meaningful audience engagement."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "YouTube SEO Methods We Use",
                            "layout": "grid",
                            "items": [
                                ("YouTube Keyword Research", "Identify relevant keywords and search phrases used by audiences to discover videos.", "search"),
                                ("Video Title and Description Optimization", "Create informative titles and descriptions that clearly explain video content.", "file-text"),
                                ("Thumbnail Designing", "Design relevant and attractive thumbnails that communicate the video topic.", "image"),
                                ("YouTube Channel Optimization", "Improve channel descriptions, branding, playlists and channel organization.", "youtube"),
                                ("Tags and Metadata Optimization", "Use relevant tags, categories, captions and metadata to describe video content.", "tags"),
                                ("Video Content Optimization", "Improve video structure, introductions, content relevance and viewer experience.", "video"),
                                ("YouTube Analytics and Performance Tracking", "Monitor impressions, click-through rates, watch time and audience retention.", "chart-line"),
                                ("Video Promotion and Distribution", "Promote videos through relevant social media channels, websites and campaigns.", "share-2"),
                            ],
                        },
                        {
                            "type": "benefits",
                            "heading": "Benefits of YouTube SEO",
                            "layout": "list",
                            "items": [
                                ("Better Video Visibility", "Improve the chances of videos appearing for relevant searches."),
                                ("Increased Organic Reach", "Make content discoverable by audiences interested in your offerings."),
                                ("More Audience Engagement", "Encourage viewers to watch, interact with and explore your content."),
                                ("Brand Awareness", "Build a recognizable business identity through consistent video content."),
                                ("Website Traffic", "Direct interested viewers to your website and business pages."),
                                ("Long-Term Content Value", "Well-optimized videos can continue attracting viewers after publication."),
                                ("Performance Insights", "Use YouTube Analytics to understand viewer behaviour."),
                                ("Business Growth", "Build another digital channel for communicating products and services."),
                            ],
                        },
                        {
                            "type": "process",
                            "heading": "Our YouTube Channel Optimization Process",
                            "items": [
                                ("Channel and Competitor Analysis", "Review the existing channel, content, audience and relevant competitors."),
                                ("Keyword Research and Strategy", "Identify relevant search terms and prepare an optimization strategy."),
                                ("Channel Optimization", "Improve channel branding, descriptions, playlists and organization."),
                                ("Video Optimization", "Optimize video titles, descriptions, thumbnails, tags and captions."),
                                ("Publishing and Promotion", "Publish optimized videos and distribute them through relevant channels."),
                                ("Analytics and Improvements", "Review performance data and identify opportunities for improvement."),
                            ],
                        },
                        {
                            "type": "why_choose",
                            "heading": "Why Choose Eternal Digi?",
                            "items": [
                                ("Strategic Video SEO Planning", "Plan video optimization around relevant search topics."),
                                ("Customized Thumbnail Designing", "Create thumbnails suitable for your video content."),
                                ("Channel Branding", "Improve the presentation and organization of your channel."),
                                ("Keyword-Focused Optimization", "Optimize video metadata around relevant search terms."),
                                ("Performance Monitoring", "Review channel and video performance."),
                                ("Digital Marketing Support", "Connect video promotion with broader digital marketing activities."),
                            ],
                        },
                        {
                            "type": "cta",
                            "heading": "Ready to Grow Your YouTube Channel?",
                            "content": "Let Eternal Digi help improve your YouTube channel visibility, optimize your video content and build a stronger digital presence. Share your business requirements with us to receive a customized YouTube SEO strategy.",
                            "subheading": "Get Free Quote",
                        },
                    ],
                },
            ],
        },
        {
            "title": "Website Designing",
            "slug": "website-designing",
            "description": (
                "Professional website designing and WordPress website "
                "development for different business requirements."
            ),
            "order": 2,
            "services": [
                {
                    "title": "Website Designing",
                    "slug": "website-designing",
                    "short": "Professional and user-friendly website designing for businesses.",
                    "description": (
                        "We design websites keeping your business vision in mind, "
                        "with attention to navigation, information presentation "
                        "and user experience. We use WordPress CMS to make routine "
                        "website content and image maintenance convenient."
                    ),
                    "seo_title": "Website Designing Services | Eternal Digi",
                    "seo_description": "Professional WordPress website designing for company websites, news portals, e-commerce, job portals and more.",
                    "order": 1,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "Professional Website Designing for Your Business",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "Website Designing Services",
                            "content": (
                                "A website is the face of any business. Appropriate "
                                "website design makes it easier for customers to "
                                "understand your business offerings.\n\n"
                                "We design websites keeping your vision in mind "
                                "and aim to provide visitors with a comfortable "
                                "and informative experience.\n\n"
                                "Latest technology, modern techniques and a "
                                "professional approach guide our website design "
                                "process. We focus on navigation and information "
                                "presentation to make it convenient for users "
                                "to explore your website and connect with you."
                            ),
                        },
                        {
                            "type": "image_text",
                            "heading": "WordPress Website Development",
                            "layout": "left",
                            "content": (
                                "We use WordPress CMS to build different types "
                                "of websites for convenient maintenance.\n\n"
                                "WordPress allows clients to update website "
                                "content and images whenever required. We prefer "
                                "WordPress because it offers an accessible "
                                "content management experience and reduces "
                                "dependency on designers for routine changes."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "Website Categories We Build",
                            "layout": "grid",
                            "items": [
                                ("Company Websites", "Professional websites presenting company information and business offerings.", "building-2"),
                                ("News Websites", "Websites for publishing news, articles and updates.", "newspaper"),
                                ("Online Educational Portals", "Educational websites and portals for online learning information.", "graduation-cap"),
                                ("Listing Websites", "Websites for organizing and presenting listings.", "list"),
                                ("Directory Websites", "Directory platforms for presenting organized business or service information.", "network"),
                                ("E-Commerce Websites", "Online stores for presenting products and supporting online purchases.", "shopping-cart"),
                                ("Job Portals", "Platforms for publishing job opportunities and managing job information.", "briefcase-business"),
                                ("Landing Pages", "Focused pages for presenting specific products, services or campaigns.", "panels-top-left"),
                            ],
                        },
                        {
                            "type": "features",
                            "heading": "Technology We Use",
                            "content": (
                                "Our website designing process uses modern web "
                                "technologies and tools suitable for the project "
                                "requirements. The original website provides a "
                                "technology graphic for this section."
                            ),
                        },
                        {
                            "type": "process",
                            "heading": "Our Web Designing Workflow",
                            "items": [
                                ("Domain + Hosting", "Set up the website domain and hosting environment."),
                                ("Themes + Plugins", "Select and configure suitable themes and plugins."),
                                ("Website Designing", "Design and develop the website according to business requirements."),
                                ("Testing & Corrections", "Test website functionality and make necessary corrections."),
                                ("Website Live", "Publish the website and make it accessible to visitors."),
                            ],
                        },
                        {
                            "type": "cta",
                            "heading": "Do You Want to Grow and Scale Your Business?",
                            "content": "Please send us your details and business requirements to receive a better quote for digital marketing and web designing services.",
                            "subheading": "Get Free Quote",
                        },
                    ],
                },
            ],
        },
        {
            "title": "Graphic Designing",
            "slug": "graphic-designing",
            "description": (
                "Creative graphic designing services for business branding, "
                "websites, social media and marketing communication."
            ),
            "order": 3,
            "services": [
                {
                    "title": "Graphic Designing",
                    "slug": "graphic-designing",
                    "short": "Customized graphic designing services for business branding and digital marketing.",
                    "description": (
                        "Graphic designing plays an important role in online "
                        "presence and digital marketing. We create customized "
                        "visuals to explain products and services through "
                        "websites and social media platforms."
                    ),
                    "seo_title": "Graphic Designing Services | Eternal Digi",
                    "seo_description": "Logo, website banner, brochure, flyer, social media post, poster, business card and restaurant menu designing.",
                    "order": 1,
                    "sections": [
                        {
                            "type": "hero",
                            "heading": "Creative Graphic Designing Services for Your Business",
                            "layout": "right",
                        },
                        {
                            "type": "intro",
                            "heading": "Graphic Designing Services",
                            "content": (
                                "Graphic designing has become the heart of online "
                                "presence and digital marketing nowadays. The "
                                "entire digital marketing concept is based on "
                                "graphic designing. Graphic designing services "
                                "are essential for explaining products or services "
                                "through websites and social media.\n\n"
                                "We use professional graphic designing tools "
                                "to deliver quality output. We focus on customized "
                                "images that communicate more information about "
                                "your products or services to your target audience.\n\n"
                                "We have an experienced team for logo designing, "
                                "website banner designing, brochure designing, "
                                "flyer designing, social media custom post "
                                "designing, poster designing, business card "
                                "designing and restaurant menu designing."
                            ),
                        },
                        {
                            "type": "cards",
                            "heading": "Graphic Designing Services",
                            "layout": "grid",
                            "items": [
                                ("Logo Designing", "Logo is the brand identification of any business. We create customized logos.", "palette"),
                                ("Website Banners", "Website banners communicate your business offerings. We design banners effectively.", "image"),
                                ("Brochure Design", "Brochures present consolidated information about your business. We do it with care.", "book-open"),
                                ("Flyers Designing", "Flyers provide information or offers about your company's products or services at particular events.", "file-image"),
                                ("Social Media Posts", "Social media promotions help communicate your activities and offers to target audiences.", "instagram"),
                                ("Posters Designing", "Posters help your audience recognize your company branding.", "panels-top-left"),
                                ("Business Cards Designing", "Business cards help people communicate with you effectively.", "contact"),
                                ("Restaurant Menu", "A menu is very important for restaurant businesses. We design it with care.", "utensils"),
                            ],
                        },
                        {
                            "type": "cta",
                            "heading": "Do You Want to Grow and Scale Your Business?",
                            "content": "Share your business requirements with us to discuss graphic designing and digital marketing services.",
                            "subheading": "Get Free Quote",
                        },
                    ],
                },
            ],
        },
    ]

    # ---------------------------------------------------------
    # POPULATION HELPERS
    # ---------------------------------------------------------

    def create_section(self, service, data, order):
        section, created = ServiceSection.objects.update_or_create(
            service=service,
            section_type=data["type"],
            heading=data["heading"],
            defaults={
                "subheading": data.get("subheading", ""),
                "content": data.get("content", ""),
                "layout_style": data.get("layout", "full"),
                "display_order": order,
                "is_active": True,
            },
        )

        # Keep section items synchronized with the supplied content.
        items = data.get("items", [])

        for index, item in enumerate(items, start=1):
            if len(item) == 3:
                title, description, icon = item
            else:
                title, description = item
                icon = ""

            ServiceSectionItem.objects.update_or_create(
                section=section,
                title=title,
                defaults={
                    "description": description,
                    "icon": icon,
                    "display_order": index,
                    "is_active": True,
                },
            )

        return section

    @transaction.atomic
    def handle(self, *args, **options):
        company, company_created = Company.objects.update_or_create(
            slug=self.COMPANY["slug"],
            defaults={
                "name": self.COMPANY["name"],
                "description": self.COMPANY["description"],
                "is_active": True,
            },
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"{'Created' if company_created else 'Updated'} company: {company.name}"
            )
        )

        category_count = 0
        service_count = 0
        section_count = 0
        item_count = 0

        for category_data in self.CATEGORIES:
            category, _ = ServiceCategory.objects.update_or_create(
                company=company,
                slug=category_data["slug"],
                defaults={
                    "title": category_data["title"],
                    "description": category_data["description"],
                    "display_order": category_data["order"],
                    "is_active": True,
                },
            )

            category_count += 1

            self.stdout.write(
                self.style.SUCCESS(f"Category: {category.title}")
            )

            for service_data in category_data["services"]:
                service, _ = Service.objects.update_or_create(
                    company=company,
                    slug=service_data["slug"],
                    defaults={
                        "category": category,
                        "title": service_data["title"],
                        "short_description": service_data["short"],
                        "description": service_data["description"],
                        "seo_title": service_data["seo_title"],
                        "seo_description": service_data["seo_description"],
                        "display_order": service_data["order"],
                        "is_featured": service_data["order"] == 1,
                        "is_active": True,
                        "parent_service": None,
                    },
                )

                service_count += 1

                self.stdout.write(
                    self.style.SUCCESS(f"  Service: {service.title}")
                )

                for index, section_data in enumerate(
                    service_data["sections"], start=1
                ):
                    section = self.create_section(
                        service,
                        section_data,
                        index,
                    )

                    section_count += 1
                    item_count += len(section_data.get("items", []))

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS("=" * 55))
        self.stdout.write(self.style.SUCCESS("ETERNAL DIGI POPULATION COMPLETE"))
        self.stdout.write(self.style.SUCCESS("=" * 55))
        self.stdout.write(f"Company: {company.name}")
        self.stdout.write(f"Categories processed: {category_count}")
        self.stdout.write(f"Services processed: {service_count}")
        self.stdout.write(f"Sections processed: {section_count}")
        self.stdout.write(f"Section items processed: {item_count}")
        self.stdout.write("")
        self.stdout.write(
            self.style.WARNING(
                "ImageField values were left unchanged. Upload the original "
                "image files separately through Django admin or media storage."
            )
        )
