# enhanced_sales_bot.py (UPDATED VERSION)
"""
Enhanced sales bot with improved handoff logic and better response generation
"""

import streamlit as st
from human_like_sales_bot import HumanLikeSalesBot
from enhanced_conversation_utils import ContactManager, EnhancedConversationMemory
import re

class EnhancedSalesBot(HumanLikeSalesBot):
    def __init__(self):
        super().__init__()
        self.contact_manager = ContactManager()
        self.enhanced_memory = EnhancedConversationMemory()
        self.conversation_turns = 0
    
    def improved_detect_pricing_request(self, user_input: str) -> bool:
        """More accurate pricing detection"""
        user_lower = user_input.lower().strip()
        
        pricing_keywords = ['price', 'pricing', 'cost', 'quote', 'estimate', 'budget', 'fee', 'charge']
        pricing_phrases = [
            'how much', 'what does it cost', 'what is the price', 
            'pricing for', 'cost of', 'get a quote', 'how much will it cost',
            'what are your rates', 'what do you charge'
        ]
        
        # Check for explicit pricing phrases
        if any(phrase in user_lower for phrase in pricing_phrases):
            return True
        
        # Check if they're asking about pricing with question words
        if any(kw in user_lower for kw in pricing_keywords):
            question_indicators = ['?', 'what', 'how', 'tell me', 'want to know', 'need to know', 'looking for']
            if any(q in user_lower for q in question_indicators):
                # Make sure it's not just mentioning services
                service_mentions = ['what services', 'what do you offer', 'tell me about services', 'services you']
                if not any(sv in user_lower for sv in service_mentions):
                    return True
        
        return False
    
    def should_handoff_to_human(self, user_input: str, current_context: dict) -> bool:
        """Improved handoff decision logic"""
        user_lower = user_input.lower()
        
        # Always handoff if contact info is collected
        if self.enhanced_memory.collected_contact_info:
            return True
        
        # Handoff for explicit pricing requests
        if self.improved_detect_pricing_request(user_input):
            return True
        
        # Handoff after multiple contact requests
        if self.enhanced_memory.contact_requests >= 2:
            return True
        
        # Handoff for complex enterprise inquiries
        complex_enterprise_terms = [
            'enterprise', 'custom integration', 'complex system', 'multiple platforms',
            'legacy system migration', 'regulatory compliance', 'security certification',
            'sla', 'service level agreement', 'enterprise agreement'
        ]
        
        if any(term in user_lower for term in complex_enterprise_terms):
            return True
        
        # Don't handoff for general inquiries
        general_inquiries = [
            'what services', 'what do you do', 'tell me about', 'how does it work',
            'portfolio', 'previous work', 'case studies', 'examples'
        ]
        
        if any(inquiry in user_lower for inquiry in general_inquiries):
            return False
        
        return False
    
    def enhanced_process_user_input(self, user_input: str, conversation_history: list = None) -> dict:
        """Enhanced processing with improved handoff logic"""
        self.conversation_turns += 1
        
        # Update conversation memory
        self.enhanced_memory.add_exchange(user_input, "")
        
        # Check if this is a response to contact request
        if self.enhanced_memory.contact_requests > 0 and self.detect_contact_info_response(user_input):
            return self.process_contact_info(user_input)
        
        # Check if we should handoff to human
        if self.should_handoff_to_human(user_input, self.enhanced_memory.current_context):
            return self.create_enhanced_handoff()
        
        # Use RAG with conversation history
        if self.rag_enabled and self.rag_system and self.rag_system.is_ready():
            try:
                rag_result = self.rag_system.get_rag_response(user_input, 
                    self.agents[self.current_agent]['name'], conversation_history)
                
                if rag_result['confidence'] > 0.15:  # Slightly higher confidence threshold
                    return {
                        'response': rag_result['response'],
                        'agent_name': self.agents[self.current_agent]['name'],
                        'agent_title': self.agents[self.current_agent]['title'],
                        'handoff_triggered': False,
                        'confidence': rag_result['confidence'],
                        'context_used': rag_result.get('context_used', [])
                    }
            except Exception as e:
                print(f"❌ RAG error: {e}")
        
        # Enhanced contextual fallback
        context_summary = self.enhanced_memory.get_recent_context()
        fallback_response = self._get_enhanced_contextual_fallback(user_input, context_summary)
        
        # Add contact request for pricing inquiries
        if self.improved_detect_pricing_request(user_input):
            self.enhanced_memory.add_contact_request()
            if not fallback_response.get('handoff_triggered'):
                fallback_response['response'] += "\n\n" + self.contact_manager.request_contact_info(
                    self.session_id, "pricing"
                )
        
        return fallback_response
    
    def _get_enhanced_contextual_fallback(self, user_input: str, context: dict) -> dict:
        """Improved contextual fallback responses"""
        user_lower = user_input.lower()
        agent_name = self.agents[self.current_agent]['name']
        
        # Service inquiries
        if any(phrase in user_lower for phrase in ['what services', 'what do you offer', 'services you provide']):
            response = self._get_services_response(agent_name)
        
        # Web development
        elif any(word in user_lower for word in ['website', 'web development', 'create website']):
            response = self._get_web_development_response(agent_name)
        
        # Mobile apps
        elif any(phrase in user_lower for phrase in ['mobile app', 'ios', 'android']):
            response = self._get_mobile_app_response(agent_name)
        
        # Portfolio requests
        elif any(phrase in user_lower for phrase in ['portfolio', 'previous work', 'case studies', 'examples']):
            response = self._get_portfolio_response(agent_name)
        
        # Process inquiries
        elif any(phrase in user_lower for phrase in ['process', 'how does it work', 'methodology']):
            response = self._get_process_response(agent_name)
        
        else:
            # Generic but helpful response
            response = f"Hi! I'm {agent_name} from TechCulture.ai. We're a team of 50+ technology experts who've delivered 1000+ successful projects.\n\nWe specialize in:\n• Website & E-Commerce Development\n• Mobile Applications (iOS & Android)\n• Custom Business Software\n• Digital Marketing & SEO\n• AI & Technology Solutions\n\nWhat specific help do you need with your project?"
        
        return {
            'response': response,
            'agent_name': agent_name,
            'agent_title': self.agents[self.current_agent]['title'],
            'handoff_triggered': False,
            'confidence': 0.5,
            'context_used': []
        }
    
    def _get_services_response(self, agent_name: str) -> str:
        return f"**TechCulture.ai Services Overview** 🚀\n\nI'm {agent_name}, and we provide comprehensive technology solutions:\n\n**🎯 Development Services:**\n• Website Design & Development\n• E-Commerce Development\n• Mobile Apps (iOS & Android)\n• Custom Software (CRM, ERP, LMS)\n• API Development & Integration\n\n**📈 Growth Services:**\n• Digital Marketing & SEO\n• AI & Chatbot Solutions\n• Cloud & Security Services\n• Big Data Analytics\n\n**🏢 Industry Expertise:**\nWe serve 30+ industries including FinTech, Healthcare, Retail, Education, and more!\n\nWhich service would you like to explore first?"
    
    def _get_web_development_response(self, agent_name: str) -> str:
        return f"**Website Development** 🎨\n\nAs {agent_name}, I specialize in creating websites that drive business growth. We offer:\n\n• **Custom Design** - Unique, brand-reflecting designs\n• **E-Commerce Solutions** - Full online store development\n• **CMS Development** - WordPress, Custom CMS\n• **Web Applications** - Complex business systems\n• **Performance Optimization** - Fast loading speeds\n\nWe've built websites that increased client conversions by 300%. What specific features do you need?"
    
    def _get_mobile_app_response(self, agent_name: str) -> str:
        return f"**Mobile App Development** 📱\n\nWe build native and cross-platform apps:\n\n• **Native iOS Apps** - Swift, SwiftUI\n• **Native Android Apps** - Kotlin, Java\n• **Cross-Platform Apps** - React Native, Flutter\n• **App Store Optimization** - Get more downloads\n• **Backend Integration** - APIs, cloud services\n\nOur apps have been downloaded 1M+ times. What's your app idea?"
    
    def _get_portfolio_response(self, agent_name: str) -> str:
        return f"You can explore our complete portfolio at: **https://techculture.ai/portfolio**\n\n**Recent Success Stories:**\n• E-commerce platforms generating $500K+ monthly revenue\n• Mobile apps with 100,000+ downloads\n• Enterprise systems handling millions of users\n• AI solutions achieving 50% cost reduction\n\nI can have our team send specific case studies relevant to your industry. What's your business domain?"
    
    def _get_process_response(self, agent_name: str) -> str:
        return f"**Our Development Process** 🔄\n\nWe follow a proven 5-phase approach:\n\n1. **Discovery & Strategy** - Deep requirement analysis\n2. **Design & Planning** - UX/UI and technical architecture\n3. **Development & Testing** - Agile development with QA\n4. **Deployment & Launch** - Smooth production deployment\n5. **Support & Optimization** - Ongoing maintenance\n\nThis ensures 95% client satisfaction and on-time delivery. Ready to discuss your project?"