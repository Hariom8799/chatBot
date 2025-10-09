"""
Configuration settings for TechCulture.ai Human-like Sales Bot
"""

import os
from typing import Dict, List, Any

# Business Information
BUSINESS_CONFIG = {
    "company_name": "TechCulture.ai",
    "website": "https://techculture.ai/",
    "description": "Leading technology solutions company specializing in digital transformation",
    "founded": "2020",
    "team_size": "50+ experts",
    "clients_served": "500+",
    "projects_completed": "1000+",
    "contact_email": "sales@techculture.ai",
    "phone": "+1-800-TECHCULT"
}

# Services Configuration
SERVICES_CONFIG = {
    "web_development": {
        "name": "Web Development & Design",
        "tagline": "Beautiful, fast websites that convert",
        "description": "We create cutting-edge websites that convert visitors into customers. Our team builds responsive, fast, and SEO-optimized websites using the latest technologies.",
        "features": [
            "Custom responsive design",
            "E-commerce platforms (Shopify, WooCommerce, Custom)",
            "Content Management Systems",
            "Progressive Web Applications (PWAs)",
            "Website maintenance & support",
            "Performance optimization",
            "Third-party integrations",
            "Database design & development"
        ],
        "technologies": ["React", "Next.js", "Vue.js", "Angular", "Node.js", "Python", "PHP", "WordPress"],
        "pricing_range": "$2,000 - $50,000+",
        "timeline": "2-12 weeks",
        "portfolio_highlights": [
            "E-commerce platform generating $500K+ monthly revenue",
            "Corporate website with 300% increase in conversions",
            "SaaS application serving 10,000+ users"
        ]
    },
    "app_development": {
        "name": "Mobile App Development",
        "tagline": "Apps that users love and businesses need",
        "description": "Native and cross-platform mobile apps that engage users and drive business growth. From concept to App Store deployment.",
        "features": [
            "Native iOS development (Swift)",
            "Native Android development (Kotlin)",
            "Cross-platform apps (Flutter, React Native)",
            "App Store optimization",
            "Push notifications",
            "In-app purchases",
            "Analytics integration",
            "Backend API development"
        ],
        "technologies": ["Swift", "Kotlin", "Flutter", "React Native", "Xamarin", "Firebase"],
        "pricing_range": "$5,000 - $100,000+",
        "timeline": "3-16 weeks",
        "portfolio_highlights": [
            "Fitness app with 100K+ downloads",
            "Food delivery app processing 1000+ orders daily",
            "Business productivity app featured on App Store"
        ]
    },
    "digital_marketing": {
        "name": "Digital Marketing & Growth",
        "tagline": "ROI-driven marketing that delivers results",
        "description": "Data-driven marketing strategies that increase brand visibility, generate leads, and boost sales. We focus on measurable ROI.",
        "features": [
            "Social media marketing (Facebook, Instagram, LinkedIn, TikTok)",
            "Google Ads & PPC campaigns",
            "Search Engine Optimization (SEO)",
            "Content marketing & copywriting",
            "Email marketing automation",
            "Influencer marketing",
            "Marketing analytics & reporting",
            "Conversion rate optimization"
        ],
        "technologies": ["Google Analytics", "Facebook Ads Manager", "Google Ads", "HubSpot", "Mailchimp", "Hootsuite"],
        "pricing_range": "$1,000 - $10,000+ monthly",
        "timeline": "Ongoing campaigns",
        "portfolio_highlights": [
            "$2M+ revenue generated for clients",
            "300% increase in organic traffic",
            "5x improvement in conversion rates"
        ]
    },
    "seo_optimization": {
        "name": "SEO & Search Marketing",
        "tagline": "Get found on Google organically",
        "description": "Advanced SEO strategies that get your business found on Google. We focus on long-term organic growth and sustainable rankings.",
        "features": [
            "Comprehensive SEO audits",
            "Keyword research & strategy",
            "On-page optimization",
            "Technical SEO improvements",
            "Local SEO for businesses",
            "Link building campaigns",
            "Content optimization",
            "SEO monitoring & reporting"
        ],
        "technologies": ["Google Search Console", "SEMrush", "Ahrefs", "Screaming Frog", "Moz"],
        "pricing_range": "$800 - $5,000+ monthly",
        "timeline": "3-6 months for results",
        "portfolio_highlights": [
            "200+ #1 Google rankings achieved",
            "500% increase in organic traffic",
            "First page rankings for competitive keywords"
        ]
    }
}

# Sales Agents Configuration
AGENTS_CONFIG = {
    "sarah": {
        "name": "Sarah Johnson",
        "title": "Senior Sales Consultant",
        "personality": "friendly, detail-oriented, and consultative",
        "specialties": ["Web Development", "E-commerce"],
        "experience": "8 years",
        "greeting_styles": [
            "Hi there! I'm Sarah, your dedicated sales consultant. I love helping businesses grow through technology!",
            "Hello! Sarah here from TechCulture.ai. I specialize in finding the perfect web solutions for businesses like yours!",
            "Hey! I'm Sarah, and I'm super excited to learn about your project. Let's build something amazing together!"
        ],
        "communication_style": "Uses emojis, asks detailed questions, focuses on business impact",
        "closing_phrases": [
            "Does this sound like something that could work for your business?",
            "What are your thoughts on this approach?",
            "Would you like to dive deeper into the technical details?"
        ]
    },
    "mike": {
        "name": "Mike Chen",
        "title": "Technical Sales Specialist", 
        "personality": "technical, solution-focused, and analytical",
        "specialties": ["Mobile Apps", "Complex Integrations"],
        "experience": "10 years",
        "greeting_styles": [
            "Hey! Mike here, technical sales specialist. I'm passionate about finding the perfect tech solution for your needs!",
            "Hi! I'm Mike, and I love diving into the technical details. What kind of technical challenge are you facing?",
            "Hello! Mike from TechCulture.ai. I specialize in complex technical projects and integrations."
        ],
        "communication_style": "Technical but accessible, uses specific examples, solution-oriented",
        "closing_phrases": [
            "From a technical standpoint, this would be the best approach because...",
            "Let me explain how we'd implement this technically...",
            "Would you like me to walk through the technical architecture?"
        ]
    },
    "emma": {
        "name": "Emma Rodriguez",
        "title": "Digital Marketing Expert",
        "personality": "creative, results-driven, and energetic",
        "specialties": ["Digital Marketing", "SEO", "Growth Strategies"],
        "experience": "7 years",
        "greeting_styles": [
            "Hello! Emma here, your digital marketing expert. I specialize in strategies that deliver real results!",
            "Hi! I'm Emma, and I'm all about helping businesses grow their online presence. What's your growth goal?",
            "Hey there! Emma from TechCulture.ai. I love creating marketing campaigns that actually move the needle!"
        ],
        "communication_style": "Enthusiastic, data-driven, focuses on ROI and metrics",
        "closing_phrases": [
            "The ROI potential here is really exciting!",
            "Based on our previous campaigns, I'd expect to see...",
            "Want to see some case studies of similar successes?"
        ]
    },
    "alex": {
        "name": "Alex Thompson",
        "title": "Business Development Manager",
        "personality": "strategic, consultative, and relationship-focused",
        "specialties": ["Enterprise Solutions", "Digital Transformation"],
        "experience": "12 years",
        "greeting_styles": [
            "Hi! I'm Alex, business development manager. I help companies transform their digital presence!",
            "Hello! Alex here from TechCulture.ai. I focus on strategic digital transformation for growing businesses.",
            "Hey! I'm Alex, and I love working with businesses to create comprehensive digital strategies."
        ],
        "communication_style": "Strategic, big-picture thinking, focuses on long-term value",
        "closing_phrases": [
            "How does this align with your overall business strategy?",
            "Let's think about the long-term impact on your business...",
            "What would success look like for your organization?"
        ]
    }
}

# AI Model Configuration
AI_MODEL_CONFIG = {
    "primary_model": "microsoft/DialoGPT-medium",
    "fallback_model": "microsoft/DialoGPT-small", 
    "max_response_length": 150,
    "temperature": 0.7,
    "use_gpu": True,
    "cache_responses": True
}

# Conversation Settings
CONVERSATION_CONFIG = {
    "agent_rotation_time": 300,  # 5 minutes in seconds
    "max_conversation_history": 50,
    "context_window": 10,  # Number of previous messages to consider
    "inactivity_timeout": 1800,  # 30 minutes
    "feedback_required_threshold": 3,  # Ask for feedback after 3 exchanges
}

# Pricing and Handoff Keywords
PRICING_KEYWORDS = [
    'price', 'cost', 'quote', 'estimate', 'budget', 'fee', 'charge',
    'expensive', 'cheap', 'money', 'payment', 'rates', 'pricing',
    'how much', 'what does it cost', 'affordable', 'investment'
]

OUT_OF_SCOPE_KEYWORDS = [
    'weather', 'news', 'sports', 'cooking', 'health', 'medicine',
    'legal', 'financial advice', 'personal', 'dating', 'massage',
    'restaurant', 'travel', 'music', 'movies', 'politics', 'religion',
    'recipe', 'fitness', 'workout', 'diet', 'medical condition'
]

# Response Templates (Used as fallback only)
RESPONSE_TEMPLATES = {
    "pricing_handoff": [
        "I totally understand you want to know about pricing! 💰 Every project is unique, so I'd love to connect you with our pricing specialist who can give you a personalized quote. It's completely free and you'll get accurate numbers. Sound good?",
        "Great question about pricing! 💼 Since every project has different requirements, I'd rather connect you with someone who can give you exact numbers based on your specific needs. Want me to set that up?",
        "Pricing is definitely important! 📊 Rather than give you a generic range, let me connect you with our pricing team who can create a custom quote for your project. They're really good at finding solutions that fit your budget."
    ],
    "out_of_scope": [
        "That's an interesting topic! 🤔 I specialize in helping with our technology services though. Let me connect you with someone who might be better suited for that question, or we could chat about how TechCulture.ai might help with your business needs?",
        "I wish I could help with that! 😊 I'm really focused on our tech services - web development, apps, marketing, and SEO. Is there anything in those areas I could help you with?",
        "That's outside my expertise! 🎯 I'm all about helping businesses with their digital needs. Want to chat about any technology challenges you're facing?"
    ],
    "technical_error": [
        "Oops! 🔧 I'm having a technical moment. Let me connect you with a human agent who can help you right away!",
        "Sorry about that! 😅 Looks like I hit a technical snag. Give me a second to get a human colleague to jump in and help.",
        "Technical hiccup on my end! 🛠️ Let me get one of our team members to take over and make sure you get the help you need."
    ],
    "human_handoff": [
        "I think this needs a human touch! 🤝 Let me connect you with one of our specialists who can give you the personalized attention you deserve.",
        "This is a great question for our team! 👥 I'm connecting you with a human expert who can dive deeper into this with you.",
        "Let me get you in touch with the right person! 📞 They'll be able to give you much better guidance on this."
    ]
}

# API Configuration (if using external services)
API_CONFIG = {
    "duckduckgo_instant_answer": "https://api.duckduckgo.com/",
    "timeout": 5,
    "retries": 3,
    "enable_external_api": True
}

# File Paths for data storage
FILE_PATHS = {
    "feedback_log": "data/conversation_feedback.json",
    "conversation_history": "data/conversation_history.json", 
    "user_preferences": "data/user_preferences.json",
    "analytics": "data/bot_analytics.json",
    "custom_knowledge": "data/custom_knowledge.json",
    "training_data": "data/bot_training_data.json",
    "learned_responses": "data/learned_responses.json"
}

# Feature Flags - Enable/Disable features
FEATURES = {
    "online_search": True,
    "agent_rotation": True,
    "feedback_collection": True,
    "conversation_analytics": True,
    "smart_handoff": True,
    "contextual_responses": True,
    "learning_mode": True,
    "training_wizard": True,
    "custom_knowledge_base": True,
    "sentiment_analysis": True
}

# Training Questions for different categories
TRAINING_CATEGORIES = {
    "company_overview": {
        "name": "Company Overview",
        "description": "Core information about your company",
        "questions": [
            "What makes your company unique compared to competitors?",
            "What are your company's core values?",
            "What is your company's mission statement?",
            "What industries do you primarily serve?",
            "What is your typical client profile?",
            "What is your company's vision for the next 5 years?",
            "What awards or recognitions has your company received?",
            "What is your company culture like?"
        ]
    },
    "services": {
        "name": "Services & Solutions",
        "description": "Details about your services and offerings",
        "questions": [
            "What specific problems does each of your services solve?",
            "What are the most common questions clients ask about your services?",
            "What success stories or case studies should the bot mention?",
            "What are the typical timelines for your projects?",
            "What support do you offer after project completion?",
            "What guarantees or warranties do you provide?",
            "What makes your service delivery different from competitors?",
            "What are your most popular service packages?"
        ]
    },
    "process": {
        "name": "Process & Workflow",
        "description": "How you work with clients",
        "questions": [
            "What is your typical onboarding process for new clients?",
            "How do you handle project management and communication?",
            "What information do you need from clients to start a project?",
            "How do you handle revisions and feedback?",
            "What is your payment structure?",
            "What tools do you use for client communication?",
            "How do you ensure project deadlines are met?",
            "What is your refund or cancellation policy?"
        ]
    },
    "common_questions": {
        "name": "Common Questions & FAQs",
        "description": "Frequently asked questions by clients",
        "questions": [
            "What are the top 5 questions clients always ask?",
            "How do you handle rush projects?",
            "Do you work with clients internationally?",
            "What technologies do you prefer and why?",
            "How do you ensure project quality?",
            "Do you sign NDAs or confidentiality agreements?",
            "What is your typical response time?",
            "Do you offer maintenance packages?"
        ]
    },
    "pricing": {
        "name": "Pricing & Packages",
        "description": "General pricing information (not exact quotes)",
        "questions": [
            "What factors affect pricing?",
            "What payment methods do you accept?",
            "Do you offer payment plans?",
            "What's included in your pricing?",
            "Are there any hidden fees?",
            "Do you offer discounts for long-term contracts?",
            "What's your pricing model (fixed, hourly, etc.)?",
            "What's the minimum project size you accept?"
        ]
    },
    "technology": {
        "name": "Technology & Tools",
        "description": "Technical capabilities and preferences",
        "questions": [
            "What technologies does your team specialize in?",
            "Why do you choose certain technologies over others?",
            "Do you work with legacy systems?",
            "What security measures do you implement?",
            "How do you stay updated with new technologies?",
            "What hosting solutions do you recommend?",
            "Do you provide technical documentation?",
            "What third-party integrations do you commonly implement?"
        ]
    }
}

# Bot Personality Settings
BOT_PERSONALITY = {
    "tone": "friendly, professional, helpful",
    "style": "conversational, engaging, human-like",
    "emoji_usage": "moderate",  # low, moderate, high
    "formality": "balanced",  # formal, balanced, casual
    "response_length": "medium",  # short, medium, long
    "proactive": True,  # Ask follow-up questions
    "empathetic": True  # Show understanding and empathy
}

# Learning System Configuration
LEARNING_CONFIG = {
    "min_confidence_threshold": 0.3,  # Minimum similarity score to use learned response
    "feedback_weight": {
        "positive": 1.5,
        "negative": -1.0,
        "user_correction": 2.0  # Highest priority for user-taught responses
    },
    "knowledge_decay": False,  # Whether old knowledge loses relevance over time
    "max_knowledge_entries": 1000,  # Maximum Q&A pairs to store
    "auto_learn_from_positive": True,  # Automatically learn from positive feedback
    "require_approval_for_learning": False  # Admin approval needed for new knowledge
}

# Analytics Configuration
ANALYTICS_CONFIG = {
    "track_user_journey": True,
    "track_sentiment": True,
    "track_conversation_length": True,
    "track_handoff_triggers": True,
    "track_service_interests": True,
    "generate_daily_reports": False,
    "export_format": "json"  # json, csv, both
}

# Business Hours Configuration
BUSINESS_HOURS = {
    "timezone": "America/New_York",
    "monday": {"start": "09:00", "end": "17:00"},
    "tuesday": {"start": "09:00", "end": "17:00"},
    "wednesday": {"start": "09:00", "end": "17:00"},
    "thursday": {"start": "09:00", "end": "17:00"},
    "friday": {"start": "09:00", "end": "17:00"},
    "saturday": "closed",
    "sunday": "closed",
    "holidays": []  # List of holiday dates when closed
}

# Contact Information for Human Handoff
CONTACT_CONFIG = {
    "sales_email": "sales@techculture.ai",
    "support_email": "support@techculture.ai",
    "phone": "+1-800-TECHCULT",
    "calendar_link": "https://calendly.com/techculture",
    "live_chat_available": True,
    "response_time": "within 1 hour during business hours"
}

# Security & Privacy Settings
SECURITY_CONFIG = {
    "log_user_data": True,
    "anonymize_conversations": False,
    "data_retention_days": 90,
    "gdpr_compliant": True,
    "encrypt_storage": False
}

# Environment Variables (for production)
def get_env_config():
    """Get configuration from environment variables"""
    return {
        "openai_api_key": os.getenv("OPENAI_API_KEY"),
        "huggingface_token": os.getenv("HUGGINGFACE_TOKEN"),
        "database_url": os.getenv("DATABASE_URL"),
        "redis_url": os.getenv("REDIS_URL"),
        "environment": os.getenv("ENVIRONMENT", "development"),
        "debug_mode": os.getenv("DEBUG_MODE", "false").lower() == "true",
        "log_level": os.getenv("LOG_LEVEL", "INFO")
    }

# Create data directory if it doesn't exist
def ensure_data_directory():
    """Ensure data directory exists for storing files"""
    import os
    data_dir = "data"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"✅ Created data directory: {data_dir}")
    return data_dir

# Initialize configuration on import
ensure_data_directory()

MONGODB_CONFIG = {
    "uri": "mongodb://localhost:27017/",
    "database": "techculture_sales_bot",
    "collection": "knowledge_base"
}

# RAG Configuration
RAG_CONFIG = {
    "enabled": True,
    "embedding_model": "all-MiniLM-L6-v2",  # Lightweight model
    "top_k_results": 3,
    "min_confidence": 0.3,
    "use_hybrid": True  # Use both RAG and rule-based
}