# enhanced_conversation_utils.py
"""
Enhanced utilities for contact collection and handoff management
"""

import re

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
    
    def add_contact_request(self):
        self.contact_requests += 1
    
    def should_escalate_to_human(self) -> bool:
        """Determine if conversation should be handed to human"""
        return (self.contact_requests >= 2 or 
                self.pending_handoff or
                bool(self.collected_contact_info))
    
    def get_handoff_reason(self) -> str:
        if self.collected_contact_info:
            return "contact_info_collected"
        elif self.contact_requests >= 2:
            return "multiple_contact_requests"
        elif self.pending_handoff:
            return "complex_requirement"
        return "general_handoff"