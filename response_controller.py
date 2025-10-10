"""
Response Controller with validation and structured response generation
"""

import re
from typing import Dict, List, Any

class ResponseValidator:
    def __init__(self):
        self.required_company_info = {
            "company_name": "TechCulture.ai",
            "founded": "2020", 
            "team_size": "50+",
            "mission": "Empowering businesses through innovative technology solutions",
            "clients": "500+",
            "projects": "1000+",
            "satisfaction": "95%"
        }
        
        self.service_categories = {
            "web_development": {
                "name": "Web Development & Design",
                "keywords": ["website", "web development", "web design", "e-commerce", "wordpress", "cms"],
                "description": "Beautiful, high-performance websites that turn visitors into customers",
                "features": [
                    "Custom responsive design (mobile-first)",
                    "E-commerce platforms (Shopify, WooCommerce, custom)",
                    "Progressive Web Apps (PWA)",
                    "CMS integration (WordPress, Contentful, Strapi)",
                    "Performance optimization",
                    "Security best practices"
                ]
            },
            "mobile_development": {
                "name": "Mobile App Development", 
                "keywords": ["mobile app", "ios", "android", "flutter", "react native"],
                "description": "Native and cross-platform mobile apps that users love",
                "features": [
                    "Native iOS (Swift) and Android (Kotlin) development",
                    "Cross-platform solutions (Flutter, React Native)",
                    "Backend API development", 
                    "Push notifications and real-time features",
                    "App Store Optimization (ASO)"
                ]
            },
            "digital_marketing": {
                "name": "Digital Marketing & Growth",
                "keywords": ["digital marketing", "seo", "marketing", "social media", "google ads"],
                "description": "Data-driven marketing strategies that deliver measurable results",
                "features": [
                    "Social media marketing",
                    "Google Ads and PPC campaigns", 
                    "Content marketing and copywriting",
                    "Email marketing automation",
                    "Analytics and conversion optimization"
                ]
            },
            "seo_services": {
                "name": "SEO & Search Optimization",
                "keywords": ["seo", "search optimization", "google ranking", "organic traffic"],
                "description": "Help businesses get found on Google organically",
                "features": [
                    "Comprehensive SEO audits",
                    "Keyword research and strategy",
                    "On-page optimization",
                    "Technical SEO",
                    "Local SEO for businesses"
                ]
            }
        }
    
    def validate_response(self, response: str, user_input: str, context: Dict) -> Dict:
        """Validate response against company guidelines"""
        validation_result = {
            "is_valid": True,
            "issues": [],
            "suggested_fix": None,
            "score": 0.0
        }
        
        response_lower = response.lower()
        user_input_lower = user_input.lower()
        
        # Check for hallucinations (made-up information)
        hallucinations = self.detect_hallucinations(response)
        if hallucinations:
            validation_result["is_valid"] = False
            validation_result["issues"].append(f"Hallucinated content: {hallucinations}")
        
        # Check if response matches company tone
        if not self.check_company_tone(response):
            validation_result["issues"].append("Response doesn't match company tone")
            validation_result["score"] -= 0.2
        
        # Check for required information based on user query
        query_type = self.classify_query(user_input)
        required_info = self.get_required_info_for_query(query_type)
        
        missing_info = []
        for info in required_info:
            if info not in response_lower:
                missing_info.append(info)
        
        if missing_info:
            validation_result["issues"].append(f"Missing required information: {missing_info}")
            validation_result["score"] -= 0.3
        
        # Calculate overall score
        validation_result["score"] = max(0.0, 1.0 + validation_result["score"])
        
        if not validation_result["is_valid"]:
            validation_result["suggested_fix"] = self.generate_suggested_fix(user_input, query_type, missing_info)
        
        return validation_result
    
    def detect_hallucinations(self, response: str) -> List[str]:
        """Detect made-up or incorrect information"""
        hallucinations = []
        
        # Check for made-up URLs
        url_pattern = r'https?://[^\s]+'
        urls = re.findall(url_pattern, response)
        for url in urls:
            if 'techculture.ai' not in url and 'example' not in url:
                hallucinations.append(f"Suspicious URL: {url}")
        
        # Check for made-up statistics
        stat_pattern = r'(\d+%|\$\d+[KMB]?|\d+[KMB]?\+)'
        stats = re.findall(stat_pattern, response)
        # Add validation for reasonable statistics
        
        # Check for inconsistent company info
        if 'techculture' not in response.lower():
            hallucinations.append("Missing company reference")
        
        return hallucinations
    
    def check_company_tone(self, response: str) -> bool:
        """Check if response matches company tone guidelines"""
        positive_indicators = [
            "friendly", "professional", "helpful", "solution", "partner",
            "grow", "innovative", "trusted", "quality", "transparent"
        ]
        
        negative_indicators = [
            "i don't know", "cannot help", "sorry", "unable", "can't",
            "buy now", "limited time", "cheap", "discount"
        ]
        
        response_lower = response.lower()
        
        # Check for negative indicators
        for indicator in negative_indicators:
            if indicator in response_lower:
                return False
        
        # Check for professional tone
        professional_count = sum(1 for indicator in positive_indicators if indicator in response_lower)
        return professional_count >= 2
    
    def classify_query(self, user_input: str) -> str:
        """Classify user query type"""
        user_lower = user_input.lower()
        
        if any(word in user_lower for word in ['service', 'offer', 'do', 'provide', 'capabilities']):
            return "services"
        elif any(word in user_lower for word in ['website', 'web', 'site']):
            return "web_development"
        elif any(word in user_lower for word in ['mobile', 'app', 'ios', 'android']):
            return "mobile_development"
        elif any(word in user_lower for word in ['marketing', 'seo', 'digital']):
            return "digital_marketing"
        elif any(word in user_lower for word in ['company', 'about', 'who']):
            return "company_info"
        elif any(word in user_lower for word in ['price', 'cost', 'how much']):
            return "pricing"
        else:
            return "general"
    
    def get_required_info_for_query(self, query_type: str) -> List[str]:
        """Get required information for each query type"""
        requirements = {
            "services": ["website", "mobile", "development", "marketing", "seo", "techculture"],
            "web_development": ["website", "development", "design", "responsive", "e-commerce"],
            "mobile_development": ["mobile", "app", "ios", "android", "development"],
            "digital_marketing": ["digital", "marketing", "seo", "social", "media"],
            "company_info": ["techculture", "2020", "50+", "500+", "1000+"],
            "pricing": ["custom", "quote", "specialist", "email", "consultation"]
        }
        return requirements.get(query_type, [])
    
    def generate_suggested_fix(self, user_input: str, query_type: str, missing_info: List[str]) -> str:
        """Generate a corrected response based on company guidelines"""
        if query_type == "services":
            return self.generate_services_response()
        elif query_type == "company_info":
            return self.generate_company_response()
        elif query_type in self.service_categories:
            return self.generate_service_detail_response(query_type)
        else:
            return self.generate_general_response()
    
    def generate_services_response(self) -> str:
        """Generate proper services response"""
        return f"""At TechCulture.ai, we provide comprehensive technology solutions:

🎯 **Our Core Services:**

1. **Web Development & Design** - Custom websites and web applications that drive business growth
2. **Mobile App Development** - Native iOS and Android apps that users love  
3. **Digital Marketing & Growth** - Data-driven campaigns that deliver ROI
4. **SEO Services** - Get your business found on Google organically

We've helped over 500 businesses transform their digital presence since 2020. Which area interests you most?"""

    def generate_company_response(self) -> str:
        """Generate proper company information response"""
        return f"""**TechCulture.ai** - Your Trusted Technology Partner

🏢 **Company Overview:**
- Founded: 2020
- Team: 50+ technology experts  
- Mission: Empowering businesses through innovative technology solutions
- Vision: To be the most trusted technology partner for growing businesses

📊 **Our Track Record:**
- 500+ satisfied clients
- 1000+ projects completed  
- 95% client retention rate
- 4.8/5 average project rating

We serve industries including E-commerce, Healthcare, Finance, Education, and Real Estate. How can we help your business grow?"""

    def generate_service_detail_response(self, service_type: str) -> str:
        """Generate detailed service response"""
        service = self.service_categories.get(service_type)
        if not service:
            return self.generate_services_response()
        
        return f"""**{service['name']}** 🚀

{service['description']}

**Key Features:**
{chr(10).join(['• ' + feature for feature in service['features']])}

**Our Success:**
We've delivered exceptional results for 500+ clients across 30+ industries. 

What specific requirements do you have for your {service['name'].lower()} project?"""

    def generate_general_response(self) -> str:
        """Generate general fallback response"""
        return f"""Hi! I'm from TechCulture.ai, where we help businesses grow through technology solutions.

We specialize in:
• Website Development & Design
• Mobile App Development  
• Digital Marketing & SEO
• Custom Business Software

With 50+ experts and 1000+ successful projects, we have the expertise to bring your vision to life. 

What type of project are you considering?"""


class ResponseController:
    def __init__(self):
        self.validator = ResponseValidator()
        self.conversation_history = []
    
    def process_response(self, user_input: str, rag_response: str, confidence: float) -> Dict[str, Any]:
        """Process and validate response - be more lenient with GPT-2"""
        
        # For GPT-2 responses with decent confidence, be more permissive
        # if confidence >= 0.60 and len(rag_response) > 40:
        #     # Light validation only
        #     if "techculture" in rag_response.lower() or "we" in rag_response.lower():
        #         return {
        #             "response": rag_response,
        #             "was_corrected": False,
        #             "validation_issues": [],
        #             "confidence": confidence,
        #             "source": "gpt2"
        #         }
        
        # Otherwise validate normally
        validation = self.validator.validate_response(rag_response, user_input, {})
        
        # Lower threshold for accepting responses
        if not validation["is_valid"] or confidence < 0.15:  # Lowered from 0.3
            query_type = self.validator.classify_query(user_input)
            corrected_response = self.validator.generate_suggested_fix(user_input, query_type, [])
            
            return {
                "response": corrected_response,
                "was_corrected": True,
                "original_response": rag_response,
                "validation_issues": validation["issues"],
                "confidence": 0.9,
                "source": "structured"
            }
        else:
            return {
                "response": rag_response,
                "was_corrected": False,
                "validation_issues": validation["issues"],
                "confidence": confidence,
                "source": "rag"
            }
    
    def should_use_rag(self, user_input: str) -> bool:
        """Determine if RAG should be used for this query"""
        simple_queries = [
            'hello', 'hi', 'hey', 'thanks', 'thank you', 'ok', 'okay',
            'good', 'great', 'nice', 'cool', 'awesome'
        ]
        
        return user_input.lower().strip() not in simple_queries