# enhanced_conversation_utils.py
"""
Enhanced utilities for contact collection and handoff management
"""

import re
from datetime import datetime
from typing import List, Dict, Any
import uuid

def generate_session_id():
    """Generate unique session ID"""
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


class ContactManager:
    def __init__(self):
        self.pending_contacts = {}
    
    def request_contact_info(self, session_id: str, context: str = "general") -> str:
        """Generate contact request message based on context"""
        requests = {
            "pricing": "To provide you with an accurate quote, our pricing specialist needs to understand your specific requirements. Please share:\n\n• Your email address\n• Phone number (optional)\n• Brief project description\n\nWe'll contact you within 24 hours with a detailed proposal!",
            "consultation": "I'd love to schedule a free consultation for you! Please share:\n\n• Your name\n• Email address\n• Best time to call\n• Project type (website, app, etc.)\n\nOur specialist will reach out to discuss your project in detail.",
            "portfolio": "I'll have our team send relevant case studies! Please share:\n\n• Your email address\n• Industry/domain of interest\n• Specific requirements (if any)\n\nYou'll receive personalized examples within 24 hours.",
            "general": "To connect you with the right specialist and move forward, I'll need:\n\n• Your name\n• Email address\n• Phone number (optional)\n• Brief project description\n\nWhat's the best way to contact you?"
        }
        
        return requests.get(context, requests["general"])
    
    def validate_contact_info(self, user_input: str) -> dict:
        """Validate and extract contact information from user input"""
        contact_info = {
            "email": None,
            "phone": None,
            "name": None,
            "project_info": None
        }
        
        # Email validation
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, user_input)
        if emails:
            contact_info["email"] = emails[0]
        
        # Phone validation (basic)
        phone_pattern = r'(\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4})'
        phones = re.findall(phone_pattern, user_input)
        if phones:
            contact_info["phone"] = phones[0]
        
        # Simple name extraction (look for "my name is" patterns)
        name_patterns = [
            r'my name is (\w+ \w+)',
            r'i\'m (\w+ \w+)',
            r'this is (\w+ \w+)',
            r'call me (\w+ \w+)'
        ]
        
        for pattern in name_patterns:
            match = re.search(pattern, user_input.lower())
            if match:
                contact_info["name"] = match.group(1).title()
                break
        
        return contact_info
    
    def is_contact_info_provided(self, contact_info: dict) -> bool:
        """Check if sufficient contact info is provided"""
        return bool(contact_info.get("email")) or bool(contact_info.get("phone"))

class EnhancedConversationMemory:
    def __init__(self, max_history=15):
        self.max_history = max_history
        self.history = []
        self.contact_requests = 0
        self.pending_handoff = False
        self.collected_contact_info = {}
        self.current_context = {}
    
    def add_exchange(self, user_input: str, bot_response: str, context: dict = None):
        """Add conversation exchange to memory"""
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
        """Update conversation context based on user input"""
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
    
    def add_contact_request(self):
        """Increment contact request counter"""
        self.contact_requests += 1
    
    def should_escalate_to_human(self) -> bool:
        """Determine if conversation should be handed to human"""
        return (self.contact_requests >= 2 or 
                self.pending_handoff or
                bool(self.collected_contact_info))
    
    def get_handoff_reason(self) -> str:
        """Get reason for handoff"""
        if self.collected_contact_info:
            return "contact_info_collected"
        elif self.contact_requests >= 2:
            return "multiple_contact_requests"
        elif self.pending_handoff:
            return "complex_requirement"
        return "general_handoff"