# """
# Utility functions for the TechCulture.ai Sales Bot
# """

# import json
# import datetime
# import random
# import requests
# from typing import Dict, List, Any, Optional
# import streamlit as st

# def save_conversation_data(data: Dict, filename: str):
#     """Save conversation data to JSON file"""
#     try:
#         with open(filename, 'a') as f:
#             json.dump(data, f)
#             f.write('\n')
#         return True
#     except Exception as e:
#         st.error(f"Error saving data: {e}")
#         return False

# def load_conversation_history(filename: str) -> List[Dict]:
#     """Load conversation history from file"""
#     try:
#         with open(filename, 'r') as f:
#             return [json.loads(line) for line in f if line.strip()]
#     except FileNotFoundError:
#         return []
#     except Exception as e:
#         st.error(f"Error loading history: {e}")
#         return []

# def calculate_response_time(start_time: float, end_time: float) -> float:
#     """Calculate response time in seconds"""
#     return round(end_time - start_time, 2)

# def extract_keywords(text: str) -> List[str]:
#     """Extract important keywords from text"""
#     # Simple keyword extraction (in production, use NLP libraries)
#     common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'can', 'cannot', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them'}
    
#     words = text.lower().split()
#     keywords = [word.strip('.,!?;:') for word in words if len(word) > 3 and word not in common_words]
#     return list(set(keywords))

# def format_business_hours():
#     """Format current business hours message"""
#     current_hour = datetime.datetime.now().hour
    
#     if 9 <= current_hour < 17:  # 9 AM to 5 PM
#         return "We're currently online! 🟢"
#     else:
#         return "We're currently offline, but I'm here 24/7! 🌙"

# def generate_session_id() -> str:
#     """Generate unique session ID"""
#     timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
#     random_num = random.randint(1000, 9999)
#     return f"session_{timestamp}_{random_num}"

# def clean_response_text(text: str) -> str:
#     """Clean and format response text"""
#     # Remove extra whitespace
#     text = ' '.join(text.split())
    
#     # Ensure proper sentence ending
#     if text and not text.endswith(('.', '!', '?')):
#         text += '.'
    
#     return text

# def detect_intent_confidence(user_message: str, intent_keywords: Dict[str, List[str]]) -> Dict[str, float]:
#     """Detect intent with confidence scores"""
#     message_lower = user_message.lower()
#     confidence_scores = {}
    
#     for intent, keywords in intent_keywords.items():
#         matches = sum(1 for keyword in keywords if keyword in message_lower)
#         confidence = matches / len(keywords) if keywords else 0
#         confidence_scores[intent] = round(confidence, 2)
    
#     return confidence_scores

# def format_service_info(service_data: Dict) -> str:
#     """Format service information for display"""
#     formatted = f"## {service_data['name']}\n\n"
#     formatted += f"*{service_data['tagline']}*\n\n"
#     formatted += f"{service_data['description']}\n\n"
    
#     formatted += "**What we offer:**\n"
#     for feature in service_data['features'][:5]:  # Show top 5 features
#         formatted += f"• {feature}\n"
    
#     formatted += f"\n**Technologies:** {', '.join(service_data['technologies'][:6])}\n"
#     formatted += f"**Timeline:** {service_data['timeline']}\n"
    
#     return formatted

# def get_time_based_greeting() -> str:
#     """Get greeting based on current time"""
#     current_hour = datetime.datetime.now().hour
    
#     if 5 <= current_hour < 12:
#         return "Good morning"
#     elif 12 <= current_hour < 17:
#         return "Good afternoon"  
#     elif 17 <= current_hour < 21:
#         return "Good evening"
#     else:
#         return "Hello"

# def validate_email(email: str) -> bool:
#     """Simple email validation"""
#     import re
#     pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#     return re.match(pattern, email) is not None

# def format_phone_number(phone: str) -> str:
#     """Format phone number for display"""
#     # Remove all non-digit characters
#     digits = ''.join(filter(str.isdigit, phone))
    
#     if len(digits) == 10:
#         return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
#     elif len(digits) == 11 and digits[0] == '1':
#         return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
#     else:
#         return phone  # Return original if can't format

# def calculate_project_estimate(service_type: str, complexity: str, timeline: str) -> Dict:
#     """Calculate rough project estimate (for internal use)"""
#     base_prices = {
#         "web_development": {"simple": 2000, "medium": 8000, "complex": 25000},
#         "app_development": {"simple": 5000, "medium": 15000, "complex": 50000},
#         "digital_marketing": {"simple": 1000, "medium": 3000, "complex": 8000},
#         "seo_optimization": {"simple": 800, "medium": 2000, "complex": 5000}
#     }
    
#     timeline_multipliers = {
#         "rush": 1.5,
#         "normal": 1.0,
#         "flexible": 0.9
#     }
    
#     base_price = base_prices.get(service_type, {}).get(complexity, 5000)
#     multiplier = timeline_multipliers.get(timeline, 1.0)
    
#     estimated_price = int(base_price * multiplier)
    
#     return {
#         "estimated_price": estimated_price,
#         "price_range": f"${estimated_price:,} - ${int(estimated_price * 1.5):,}",
#         "note": "This is a rough estimate. Actual pricing depends on specific requirements."
#     }

# class ConversationAnalytics:
#     """Track conversation analytics"""
    
#     def __init__(self):
#         self.session_data = {
#             "start_time": datetime.datetime.now(),
#             "messages_count": 0,
#             "user_interests": [],
#             "intents_detected": [],
#             "handoffs_triggered": 0,
#             "feedback_received": []
#         }
    
#     def track_message(self, message_type: str, intent: str = None):
#         """Track message in analytics"""
#         self.session_data["messages_count"] += 1
#         if intent:
#             self.session_data["intents_detected"].append(intent)
    
#     def track_interest(self, interest: str):
#         """Track user interest"""
#         if interest not in self.session_data["user_interests"]:
#             self.session_data["user_interests"].append(interest)
    
#     def track_handoff(self):
#         """Track handoff to human agent"""
#         self.session_data["handoffs_triggered"] += 1
    
#     def track_feedback(self, feedback_type: str):
#         """Track user feedback"""
#         self.session_data["feedback_received"].append({
#             "type": feedback_type,
#             "timestamp": datetime.datetime.now().isoformat()
#         })
    
#     def get_session_summary(self) -> Dict:
#         """Get session analytics summary"""
#         duration = datetime.datetime.now() - self.session_data["start_time"]
        
#         return {
#             **self.session_data,
#             "session_duration": str(duration).split('.')[0],  # Remove microseconds
#             "avg_messages_per_minute": round(self.session_data["messages_count"] / max(duration.total_seconds() / 60, 1), 2)
#         }


# conversation_utilities.py
import uuid
from datetime import datetime
from typing import List, Dict, Any

def generate_session_id():
    return str(uuid.uuid4())[:8]

class ConversationAnalytics:
    def __init__(self):
        self.message_count = 0
        self.handoff_count = 0
        self.service_inquiries = {}
    
    def track_message(self, service_type=None):
        self.message_count += 1
        if service_type:
            self.service_inquiries[service_type] = self.service_inquiries.get(service_type, 0) + 1

class ConversationMemory:
    def __init__(self, max_history=10):
        self.max_history = max_history
        self.history = []
        self.current_context = {}
    
    def add_exchange(self, user_input: str, bot_response: str, context: dict = None):
        exchange = {
            'user': user_input,
            'bot': bot_response,
            'timestamp': datetime.now().isoformat(),
            'context': context or {}
        }
        self.history.append(exchange)
        
        # Keep only recent history
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
        
        # Update current context
        self._update_context(user_input, bot_response)
    
    def _update_context(self, user_input: str, bot_response: str):
        user_lower = user_input.lower()
        
        # Detect service interests
        service_keywords = {
            'website': 'web_development',
            'ecommerce': 'web_development', 
            'e-commerce': 'web_development',
            'web development': 'web_development',
            'mobile app': 'app_development',
            'ios': 'app_development',
            'android': 'app_development',
            'marketing': 'digital_marketing',
            'seo': 'seo_optimization',
            'digital marketing': 'digital_marketing',
            'crm': 'custom_software',
            'erp': 'custom_software',
            'lms': 'custom_software',
            'ai': 'ai_ml',
            'machine learning': 'ai_ml',
            'chatbot': 'ai_ml',
            'api': 'custom_software',
            'cloud': 'cloud_security',
            'security': 'cloud_security',
            'big data': 'big_data'
        }
        
        for keyword, service in service_keywords.items():
            if keyword in user_lower:
                self.current_context['interested_service'] = service
                break
        
        # Detect project stage
        if any(word in user_lower for word in ['looking for', 'need', 'want', 'require']):
            self.current_context['project_stage'] = 'exploration'
        elif any(word in user_lower for word in ['price', 'cost', 'quote', 'budget']):
            self.current_context['project_stage'] = 'pricing'
        elif any(word in user_lower for word in ['start', 'begin', 'timeline', 'when']):
            self.current_context['project_stage'] = 'ready'
    
    def get_recent_context(self, last_n=3):
        """Get recent conversation context"""
        recent = self.history[-last_n:] if len(self.history) >= last_n else self.history
        context_summary = {
            'interested_service': self.current_context.get('interested_service'),
            'project_stage': self.current_context.get('project_stage', 'exploration'),
            'recent_topics': [exchange['user'] for exchange in recent]
        }
        return context_summary
    
    def get_conversation_summary(self):
        """Get summary of entire conversation"""
        if not self.history:
            return "New conversation just started."
        
        topics = []
        for exchange in self.history[-5:]:  # Last 5 exchanges
            user_msg = exchange['user'].lower()
            if any(word in user_msg for word in ['website', 'web']):
                topics.append('website development')
            elif any(word in user_msg for word in ['app', 'mobile']):
                topics.append('mobile app development')
            elif any(word in user_msg for word in ['ecommerce', 'e-commerce']):
                topics.append('ecommerce development')
            elif any(word in user_msg for word in ['marketing', 'seo']):
                topics.append('digital marketing')
        
        unique_topics = list(set(topics))
        summary = f"Conversation about: {', '.join(unique_topics) if unique_topics else 'general services'}"
        
        if self.current_context.get('interested_service'):
            summary += f". Currently focused on: {self.current_context['interested_service']}"
        
        return summary