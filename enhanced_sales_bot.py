"""
Enhanced sales bot with response controller
"""

from human_like_sales_bot import HumanLikeSalesBot
from response_controller import ResponseController

class StableEnhancedSalesBot(HumanLikeSalesBot):
    def __init__(self):
        super().__init__()
        self.response_controller = ResponseController()
    
    def process_user_input(self, user_input: str, conversation_history: list = None) -> dict:
        agent_info = self.agents[self.current_agent]
        agent_name = agent_info['name']
        
        # Handle simple greetings with consistent responses
        simple_responses = self.handle_simple_queries(user_input)
        if simple_responses:
            return simple_responses
        
        # Check for pricing (handoff)
        if self.detect_pricing_request(user_input):
            return {
                'response': self.create_handoff_message(agent_name, "pricing"),
                'agent_name': agent_name,
                'agent_title': agent_info['title'],
                'handoff_triggered': True,
                'handoff_reason': 'pricing_inquiry',
                'confidence': 0.95,
                'context_used': []
            }
        
        # Check for out-of-context
        if self.detect_out_of_context(user_input):
            return {
                'response': self.create_out_of_context_message(agent_name),
                'agent_name': agent_name,
                'agent_title': agent_info['title'],
                'handoff_triggered': False,
                'confidence': 0.8,
                'context_used': []
            }
        
        # Always try RAG/GPT-2 first for substantial queries
        if self.rag_enabled and self.rag_system and self.rag_system.is_ready():
            try:
                rag_result = self.rag_system.get_rag_response(user_input, agent_name, conversation_history)
                
                # Be more accepting of GPT-2 responses
                if rag_result['confidence'] > 0.2 and len(rag_result['response']) > 40:
                    # Light processing only
                    return {
                        'response': rag_result['response'],
                        'agent_name': agent_name,
                        'agent_title': agent_info['title'],
                        'handoff_triggered': False,
                        'confidence': rag_result['confidence'],
                        'context_used': rag_result.get('context_used', []),
                        'source': 'gpt2'
                    }
            except Exception as e:
                print(f"❌ RAG error: {e}")
        
        # Only use structured fallback if GPT-2 really failed
        query_type = self.response_controller.validator.classify_query(user_input)
        fallback_response = self.response_controller.validator.generate_suggested_fix(user_input, query_type, [])
        
        return {
            'response': fallback_response,
            'agent_name': agent_name,
            'agent_title': agent_info['title'],
            'handoff_triggered': False,
            'confidence': 0.5,
            'context_used': [],
            'source': 'fallback'
        }

    def handle_simple_queries(self, user_input: str) -> dict:
        """Handle simple queries with consistent responses"""
        user_lower = user_input.lower().strip()
        agent_info = self.agents[self.current_agent]
        
        simple_responses = {
            'hello': f"👋 Hi there! I'm {agent_info['name']}, {agent_info['title']} at TechCulture.ai. How can I help you with technology solutions today?",
            'hi': f"👋 Hello! I'm {agent_info['name']} from TechCulture.ai. What brings you here today?",
            'hey': f"👋 Hey! I'm {agent_info['name']} with TechCulture.ai. How can I assist with your technology needs?",
            'thanks': "You're welcome! 😊 Is there anything else I can help you with?",
            'thank you': "You're very welcome! 🎉 Let me know if you have any other questions about our services.",
            'ok': "Great! What would you like to know about our technology services?",
            'okay': "Perfect! How can I help you with websites, mobile apps, or digital solutions?",
            'good': "That's wonderful! 😊 What can I help you with today?",
            'great': "Excellent! 🚀 What would you like to know about TechCulture.ai?",
            'nice': "Thank you! 😊 How can I assist you with technology solutions?"
        }
        
        if user_lower in simple_responses:
            return {
                'response': simple_responses[user_lower],
                'agent_name': agent_info['name'],
                'agent_title': agent_info['title'],
                'handoff_triggered': False,
                'confidence': 0.9,
                'context_used': []
            }
        
        return None