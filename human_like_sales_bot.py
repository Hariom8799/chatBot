# import streamlit as st
# import datetime
# import time
# import random
# import os
# import warnings
# warnings.filterwarnings("ignore")

# from techculture_bot_config import *
# from conversation_utilities import *
# from rag_system_gpt2 import ConversationalRAGSystem, parse_business_config_file
# from conversation_trainer import ConversationTrainer

# # class HumanLikeSalesBot:
# #     def __init__(self):
# #         self.business_info = BUSINESS_CONFIG
# #         self.services = SERVICES_CONFIG
# #         self.agents = AGENTS_CONFIG
        
# #         self.current_agent = self.select_initial_agent()
# #         self.session_id = generate_session_id()
        
# #         self.analytics = ConversationAnalytics()
        
# #         self.rag_enabled = RAG_CONFIG.get('enabled', True)
# #         self.rag_system = None
        
# #         # Initialize trainer
# #         mongo_uri = os.getenv('MONGODB_URI', MONGODB_CONFIG['uri'])
# #         mongo_db = os.getenv('MONGODB_DATABASE', MONGODB_CONFIG['database'])
# #         self.trainer = ConversationTrainer(mongo_uri, mongo_db)
        
# #         if self.rag_enabled:
# #             self.init_rag()
    
# #     def init_rag(self):
# #         """Initialize RAG with GPT-2"""
# #         try:
# #             print("🚀 Starting RAG with GPT-2...")
            
# #             mongo_uri = os.getenv('MONGODB_URI', MONGODB_CONFIG['uri'])
# #             mongo_db = os.getenv('MONGODB_DATABASE', MONGODB_CONFIG['database'])
# #             mongo_coll = os.getenv('MONGODB_COLLECTION', MONGODB_CONFIG['collection'])
            
# #             self.rag_system = ConversationalRAGSystem(mongo_uri, mongo_db, mongo_coll)
            
# #             business_data = parse_business_config_file('business_config.txt')
# #             chunks = self.rag_system.create_knowledge_chunks(business_data, self.services)
# #             self.rag_system.load_knowledge_to_mongodb(chunks)
            
# #             print("✅ RAG ready!")
            
# #         except Exception as e:
# #             print(f"❌ RAG init failed: {e}")
# #             import traceback
# #             traceback.print_exc()
# #             self.rag_system = None
# #             self.rag_enabled = False
    
# #     def select_initial_agent(self):
# #         return random.choice(list(self.agents.keys()))
    
# #     def detect_pricing_request(self, user_input: str) -> bool:
# #         """Better pricing detection - avoid false positives"""
# #         user_lower = user_input.lower().strip()
        
# #         # Must have pricing keyword AND be asking (not just mentioning)
# #         pricing_keywords = ['price', 'pricing', 'cost', 'quote', 'estimate', 'budget', 'fee', 'charge', 'pay', 'payment']
# #         pricing_phrases = ['how much', 'what does it cost', 'what is the price', 'pricing for', 'cost of', 'get a quote']
        
# #         # Check for explicit pricing phrases
# #         if any(phrase in user_lower for phrase in pricing_phrases):
# #             return True
        
# #         # Check if they're asking about pricing (not just mentioning services)
# #         if any(kw in user_lower for kw in pricing_keywords):
# #             # Make sure it's a question about pricing, not just the word appearing
# #             if any(q in user_lower for q in ['?', 'what', 'how', 'tell me', 'want to know', 'need', 'looking for']):
# #                 # But NOT if they're just asking about services
# #                 if not any(sv in user_lower for sv in ['what services', 'what do you offer', 'tell me about', 'services you']):
# #                     return True
        
# #         return False
    
# #     def create_handoff_message(self, agent_name: str, reason: str = "pricing") -> str:
# #         timestamp = datetime.datetime.now().strftime("%I:%M %p")
        
# #         message = f"Thanks for your interest! I'm {agent_name}. 🤝\n\n"
        
# #         if reason == "pricing":
# #             message += "**Regarding pricing:** Every project is unique, and we want to give you an accurate quote based on your specific requirements.\n\n"
# #             message += "🔄 **Let me connect you with our pricing specialist** who can discuss your needs and provide a custom quote.\n\n"
        
# #         message += f"⏰ Transfer initiated at {timestamp}\n"
# #         message += "📞 A team member will be with you shortly!\n\n"
# #         message += "💡 *Feel free to share more details about your project in the meantime!*"
        
# #         print(f"🔄 HANDOFF: {reason} at {timestamp}")
        
# #         return message
    
# #     def process_user_input(self, user_input: str) -> dict:
# #         agent_info = self.agents[self.current_agent]
# #         agent_name = agent_info['name']
        
# #         # Check for pricing (with better detection)
# #         if self.detect_pricing_request(user_input):
# #             return {
# #                 'response': self.create_handoff_message(agent_name, "pricing"),
# #                 'agent_name': agent_name,
# #                 'agent_title': agent_info['title'],
# #                 'handoff_triggered': True,
# #                 'handoff_reason': 'pricing_inquiry',
# #                 'confidence': 0.95,
# #                 'context_used': []
# #             }
        
# #         # Use RAG
# #         if self.rag_enabled and self.rag_system and self.rag_system.is_ready():
# #             try:
# #                 print(f"\n🔍 Query: {user_input}")
# #                 rag_result = self.rag_system.get_rag_response(user_input, agent_name)
                
# #                 if rag_result['confidence'] > 0.10:
# #                     return {
# #                         'response': rag_result['response'],
# #                         'agent_name': agent_name,
# #                         'agent_title': agent_info['title'],
# #                         'handoff_triggered': False,
# #                         'confidence': rag_result['confidence'],
# #                         'context_used': rag_result.get('context_used', [])
# #                     }
            
# #             except Exception as e:
# #                 print(f"❌ RAG error: {e}")
# #                 import traceback
# #                 traceback.print_exc()
        
# #         # Fallback
# #         return {
# #             'response': f"Hi! I'm {agent_name} from TechCulture.ai. We're a technology company with 50+ experts offering:\n\n• **Web Development**\n• **Mobile Apps**\n• **Digital Marketing**\n• **SEO Services**\n\nWe've helped 500+ clients since 2020. What would you like to know?",
# #             'agent_name': agent_name,
# #             'agent_title': agent_info['title'],
# #             'handoff_triggered': False,
# #             'confidence': 0.3,
# #             'context_used': []
# #         }
    
# #     def save_feedback(self, user_question: str, bot_response: str, rating: str, context_used: list):
# #         agent_name = self.agents[self.current_agent]['name']
# #         self.trainer.save_conversation_exchange(
# #             user_question,
# #             bot_response,
# #             rating,
# #             agent_name,
# #             context_used
# #         )

# # Update in human_like_sales_bot.py - modify the class

# class HumanLikeSalesBot:
#     def __init__(self):
#         self.business_info = BUSINESS_CONFIG
#         self.services = SERVICES_CONFIG
#         self.agents = AGENTS_CONFIG
        
#         self.current_agent = self.select_initial_agent()
#         self.session_id = generate_session_id()
        
#         self.analytics = ConversationAnalytics()
#         self.conversation_memory = ConversationMemory()
        
#         self.rag_enabled = RAG_CONFIG.get('enabled', True)
#         self.rag_system = None
        
#         # Initialize trainer
#         mongo_uri = os.getenv('MONGODB_URI', MONGODB_CONFIG['uri'])
#         mongo_db = os.getenv('MONGODB_DATABASE', MONGODB_CONFIG['database'])
#         self.trainer = ConversationTrainer(mongo_uri, mongo_db)
        
#         if self.rag_enabled:
#             self.init_rag()

#     def select_initial_agent(self):
#         """Select a random initial sales agent"""
#         return random.choice(list(self.agents.keys()))

#     def create_out_of_context_message(self, agent_name: str) -> str:
#         """Create message for out-of-context questions"""
#         return f"I understand your question, but I specialize in technology services at TechCulture.ai. 🛠️\n\n" \
#             f"We provide custom software development, websites, mobile apps, and digital solutions for businesses. " \
#             f"If you need help with technology projects, digital transformation, or building software platforms, " \
#             f"I'd be excited to assist you!\n\n" \
#             f"What type of technology challenge can I help you solve today?"

#     def process_user_input(self, user_input: str, conversation_history: list = None) -> dict:
#         agent_info = self.agents[self.current_agent]
#         agent_name = agent_info['name']
        
#         # Update conversation memory
#         self.conversation_memory.add_exchange(user_input, "")
        
#         if self.detect_out_of_context(user_input):
#             return {
#                 'response': self.create_out_of_context_message(agent_name),
#                 'agent_name': agent_name,
#                 'agent_title': agent_info['title'],
#                 'handoff_triggered': False,
#                 'confidence': 0.8,
#                 'context_used': []
#             }

#         # Check for pricing (with better detection)
#         if self.detect_pricing_request(user_input):
#             return {
#                 'response': self.create_handoff_message(agent_name, "pricing"),
#                 'agent_name': agent_name,
#                 'agent_title': agent_info['title'],
#                 'handoff_triggered': True,
#                 'handoff_reason': 'pricing_inquiry',
#                 'confidence': 0.95,
#                 'context_used': []
#             }
        
#         # Use RAG with conversation history
#         if self.rag_enabled and self.rag_system and self.rag_system.is_ready():
#             try:
#                 print(f"\n🔍 Query: {user_input}")
#                 print(f"📝 History: {len(conversation_history) if conversation_history else 0} messages")
                
#                 rag_result = self.rag_system.get_rag_response(user_input, agent_name, conversation_history)
                
#                 if rag_result['confidence'] > 0.10:
#                     # Update memory with actual response
#                     if conversation_history:
#                         self.conversation_memory.history[-1]['bot'] = rag_result['response']
                    
#                     return {
#                         'response': rag_result['response'],
#                         'agent_name': agent_name,
#                         'agent_title': agent_info['title'],
#                         'handoff_triggered': False,
#                         'confidence': rag_result['confidence'],
#                         'context_used': rag_result.get('context_used', [])
#                     }
            
#             except Exception as e:
#                 print(f"❌ RAG error: {e}")
#                 import traceback
#                 traceback.print_exc()
        
#         # Enhanced fallback with conversation context
#         context_summary = self.conversation_memory.get_recent_context()
#         fallback_response = self._get_contextual_fallback(user_input, agent_name, context_summary)
        
#         # Update memory with fallback response
#         if conversation_history:
#             self.conversation_memory.history[-1]['bot'] = fallback_response['response']
        
#         return fallback_response





#     def _get_contextual_fallback(self, user_input: str, agent_name: str, context: dict) -> dict:
#         """Context-aware fallback responses"""
#         user_lower = user_input.lower()
#         interested_service = context.get('interested_service')
        
#         # If we know what service they're interested in, provide focused response
#         if interested_service == 'web_development' and any(word in user_lower for word in ['website', 'web', 'site']):
#             response = f"**Website Development** 🎨\n\nAs {agent_name}, I specialize in creating websites that drive business growth. We offer:\n\n• **Custom Design** - Unique, brand-reflecting designs\n• **E-Commerce Solutions** - Full online store development\n• **CMS Development** - WordPress, Custom CMS\n• **Web Applications** - Complex business systems\n• **Performance Optimization** - Fast loading speeds\n\nWe've built websites that increased client conversions by 300%. What specific features do you need?"
        
#         elif interested_service == 'web_development' and any(word in user_lower for word in ['ecommerce', 'online store', 'shop']):
#             response = f"**E-Commerce Development** 🛒\n\nPerfect! We build robust online stores with:\n\n• **Multi-platform** - Shopify, WooCommerce, Magento, Custom\n• **Payment Systems** - Stripe, PayPal, Square integration\n• **Inventory Management** - Real-time stock control\n• **Mobile Optimization** - Seamless mobile shopping\n• **Security** - SSL, PCI compliance\n\nOur e-commerce solutions typically deliver 200-500% sales growth. How many products will you be selling?"
        
#         elif any(phrase in user_lower for phrase in ['services', 'what you offer', 'what do you do']):
#             response = f"**TechCulture.ai Services Overview** 🚀\n\nI'm {agent_name}, and we provide end-to-end technology solutions:\n\n**🎯 Development Services:**\n• Website & E-Commerce Development\n• Mobile Apps (iOS & Android)\n• Custom Software (CRM, ERP, LMS)\n• API Development & Integration\n\n**📈 Growth Services:**\n• Digital Marketing & SEO\n• AI & Chatbot Solutions\n• Cloud & Security Services\n• Big Data Analytics\n\n**🏢 Industry Expertise:**\nWe serve 30+ industries including FinTech, Healthcare, Retail, Education, and more!\n\nWhich service would you like to explore first?"
        
#         else:
#             # Generic but helpful response
#             conv_summary = self.conversation_memory.get_conversation_summary()
#             response = f"Hi! I'm {agent_name} from TechCulture.ai. {conv_summary}\n\nWe're a team of 50+ experts who've delivered 1000+ successful projects. We specialize in:\n\n• **Web & E-Commerce Development**\n• **Mobile Applications** \n• **Digital Marketing & SEO**\n• **Custom Business Software**\n• **AI & Technology Solutions**\n\nWhat specific help do you need with your project?"
        
#         return {
#             'response': response,
#             'agent_name': agent_name,
#             'agent_title': self.agents[self.current_agent]['title'],
#             'handoff_triggered': False,
#             'confidence': 0.4,
#             'context_used': []
#         }
    
#     def detect_out_of_context(self, user_input: str) -> bool:
#         """Detect questions outside our service scope"""
#         user_lower = user_input.lower().strip()
        
#         out_of_context_keywords = [
#             'buy', 'purchase', 'sell', 'shop', 'store', 'product', 'iphone', 
#             'smartphone', 'laptop', 'computer', 'hardware', 'device', 'sell me',
#             'how to buy', 'where to buy', 'price of', 'cost of', 'weather',
#             'news', 'sports', 'cooking', 'health', 'medicine', 'legal'
#         ]
        
#         return any(keyword in user_lower for keyword in out_of_context_keywords)





# def main():
#     st.set_page_config(
#         page_title="TechCulture.ai - GPT-2 Bot",
#         page_icon="🚀",
#         layout="wide"
#     )
    
#     st.title("🚀 TechCulture.ai - AI Sales Bot")
#     st.markdown("### *GPT-2 Medium + Conversational RAG + Fine-tuning Support*")
    
#     # Initialize
#     if 'sales_bot' not in st.session_state:
#         with st.spinner("🤖 Loading GPT-2 conversational model..."):
#             st.session_state.sales_bot = HumanLikeSalesBot()
    
#     if 'messages' not in st.session_state:
#         agent = st.session_state.sales_bot.agents[st.session_state.sales_bot.current_agent]
#         greeting = f"👋 Hi! I'm {agent['name']}, {agent['title']} at TechCulture.ai. We help businesses grow through technology - websites, apps, marketing, and SEO. What brings you here today?"
        
#         st.session_state.messages = [{"role": "assistant", "content": greeting, "context": []}]
    
#     if 'handoff_count' not in st.session_state:
#         st.session_state.handoff_count = 0
    
#     if 'feedback_given' not in st.session_state:
#         st.session_state.feedback_given = set()
    
#     # Layout
#     col1, col2 = st.columns([3, 1])
    
#     with col1:
#         # Status
#         rag_ready = st.session_state.sales_bot.rag_system and st.session_state.sales_bot.rag_system.is_ready()
#         model_name = "GPT-2 Medium" if (rag_ready and st.session_state.sales_bot.rag_system.model_loaded) else "Manual"
        
#         st.success(f"🤖 Model: {model_name} | 🔄 Handoffs: {st.session_state.handoff_count}")
        
#         # Messages
#         for idx, msg in enumerate(st.session_state.messages):
#             with st.chat_message(msg["role"]):
#                 st.markdown(msg["content"])
                
#                 if msg.get("handoff"):
#                     st.success("✅ Transferred to human")
                
#                 # Feedback buttons
#                 if msg["role"] == "assistant" and idx > 0 and idx not in st.session_state.feedback_given:
#                     st.markdown("---")
#                     col_a, col_b, col_c = st.columns(3)
                    
#                     with col_a:
#                         if st.button("👍 Good", key=f"g_{idx}"):
#                             if idx > 0:
#                                 uq = st.session_state.messages[idx-1]["content"]
#                                 br = msg["content"]
#                                 ctx = msg.get("context", [])
#                                 st.session_state.sales_bot.save_feedback(uq, br, "good", ctx)
#                                 st.session_state.feedback_given.add(idx)
#                                 st.success("✅ Thanks!")
#                                 time.sleep(0.5)
#                                 st.rerun()
                    
#                     with col_b:
#                         if st.button("⭐ Excellent", key=f"e_{idx}"):
#                             if idx > 0:
#                                 uq = st.session_state.messages[idx-1]["content"]
#                                 br = msg["content"]
#                                 ctx = msg.get("context", [])
#                                 st.session_state.sales_bot.save_feedback(uq, br, "excellent", ctx)
#                                 st.session_state.feedback_given.add(idx)
#                                 st.success("⭐ Will use for training!")
#                                 time.sleep(0.5)
#                                 st.rerun()
                    
#                     with col_c:
#                         if st.button("👎 Bad", key=f"b_{idx}"):
#                             if idx > 0:
#                                 uq = st.session_state.messages[idx-1]["content"]
#                                 br = msg["content"]
#                                 ctx = msg.get("context", [])
#                                 st.session_state.sales_bot.save_feedback(uq, br, "bad", ctx)
#                                 st.session_state.feedback_given.add(idx)
#                                 st.warning("⚠️ Will improve!")
#                                 time.sleep(0.5)
#                                 st.rerun()
    
#     with col2:
#         st.markdown("### 🏢 TechCulture.ai")
#         st.write("🤖 GPT-2 Medium")
#         st.write("💬 Conversational")
#         st.write("🎓 Trainable")
#         st.write("🔍 RAG-Enhanced")
        
#         st.markdown("---")
#         st.markdown("### 📊 Stats")
#         st.write(f"Messages: {len(st.session_state.messages)}")
#         st.write(f"Handoffs: {st.session_state.handoff_count}")
#         st.write(f"Feedback: {len(st.session_state.feedback_given)}")
        
#         st.markdown("---")
        
#         if st.button("📈 Training Data", use_container_width=True):
#             stats = st.session_state.sales_bot.trainer.get_statistics()
#             st.metric("Total", stats['total_conversations'])
#             st.metric("Excellent", stats['excellent'])
#             st.metric("Good", stats['good'])
        
#         if st.button("🔄 New Chat", use_container_width=True):
#             st.session_state.messages = [st.session_state.messages[0]]
#             st.session_state.handoff_count = 0
#             st.session_state.feedback_given = set()
#             if st.session_state.sales_bot.rag_system:
#                 st.session_state.sales_bot.rag_system.conversation_history = []
#             st.rerun()
    
#     # Chat input
#     # if prompt := st.chat_input("Ask me anything..."):
#     #     st.session_state.messages.append({"role": "user", "content": prompt, "context": []})
        
#     #     with st.chat_message("user"):
#     #         st.markdown(prompt)
        
#     #     with st.chat_message("assistant"):
#     #         with st.spinner("🤔 Generating response..."):
#     #             result = st.session_state.sales_bot.process_user_input(prompt)
#     #             st.markdown(result['response'])
                
#     #             msg_data = {
#     #                 "role": "assistant",
#     #                 "content": result['response'],
#     #                 "context": result.get('context_used', [])
#     #             }
                
#     #             if result.get('handoff_triggered'):
#     #                 msg_data['handoff'] = True
#     #                 st.session_state.handoff_count += 1
                
#     #             st.session_state.messages.append(msg_data)
        
#     #     st.rerun()

#     if prompt := st.chat_input("Ask me anything..."):
#         st.session_state.messages.append({"role": "user", "content": prompt, "context": []})
        
#         with st.chat_message("user"):
#             st.markdown(prompt)
        
#         with st.chat_message("assistant"):
#             with st.spinner("🤔 Generating response..."):
#                 # Pass conversation history to the bot
#                 result = st.session_state.sales_bot.process_user_input(prompt, st.session_state.messages[:-1])
#                 st.markdown(result['response'])
                
#                 msg_data = {
#                     "role": "assistant",
#                     "content": result['response'],
#                     "context": result.get('context_used', [])
#                 }
                
#                 if result.get('handoff_triggered'):
#                     msg_data['handoff'] = True
#                     st.session_state.handoff_count += 1
                
#                 st.session_state.messages.append(msg_data)
    
#         st.rerun()


# if __name__ == "__main__":
#     main()


# # import streamlit as st
# # import datetime
# # import time
# # import random
# # import os
# # import warnings
# # warnings.filterwarnings("ignore")

# # from techculture_bot_config import *
# # from conversation_utilities import *
# # from rag_system_gpt2 import ConversationalRAGSystem, parse_business_config_file
# # from conversation_trainer import ConversationTrainer

# # class HumanLikeSalesBot:
# #     def __init__(self):
# #         self.business_info = BUSINESS_CONFIG
# #         self.services = SERVICES_CONFIG
# #         self.agents = AGENTS_CONFIG
        
# #         self.current_agent = self.select_initial_agent()
# #         self.session_id = generate_session_id()
        
# #         self.analytics = ConversationAnalytics()
# #         self.conversation_memory = ConversationMemory()
        
# #         self.rag_enabled = RAG_CONFIG.get('enabled', True)
# #         self.rag_system = None
        
# #         # Initialize trainer
# #         mongo_uri = os.getenv('MONGODB_URI', MONGODB_CONFIG['uri'])
# #         mongo_db = os.getenv('MONGODB_DATABASE', MONGODB_CONFIG['database'])
# #         self.trainer = ConversationTrainer(mongo_uri, mongo_db)
        
# #         if self.rag_enabled:
# #             self.init_rag()
    
# #     def select_initial_agent(self):
# #         """Select a random initial sales agent"""
# #         return random.choice(list(self.agents.keys()))
    
# #     def init_rag(self):
# #         """Initialize RAG with GPT-2"""
# #         try:
# #             print("🚀 Starting RAG with GPT-2...")
            
# #             mongo_uri = os.getenv('MONGODB_URI', MONGODB_CONFIG['uri'])
# #             mongo_db = os.getenv('MONGODB_DATABASE', MONGODB_CONFIG['database'])
# #             mongo_coll = os.getenv('MONGODB_COLLECTION', MONGODB_CONFIG['collection'])
            
# #             self.rag_system = ConversationalRAGSystem(mongo_uri, mongo_db, mongo_coll)
            
# #             business_data = parse_business_config_file('business_config.txt')
# #             chunks = self.rag_system.create_knowledge_chunks(business_data, self.services)
# #             self.rag_system.load_knowledge_to_mongodb(chunks)
            
# #             print("✅ RAG ready!")
            
# #         except Exception as e:
# #             print(f"❌ RAG init failed: {e}")
# #             import traceback
# #             traceback.print_exc()
# #             self.rag_system = None
# #             self.rag_enabled = False
    
# #     def detect_pricing_request(self, user_input: str) -> bool:
# #         """Better pricing detection - avoid false positives"""
# #         user_lower = user_input.lower().strip()
        
# #         # Must have pricing keyword AND be asking (not just mentioning)
# #         pricing_keywords = ['price', 'pricing', 'cost', 'quote', 'estimate', 'budget', 'fee', 'charge', 'pay', 'payment']
# #         pricing_phrases = ['how much', 'what does it cost', 'what is the price', 'pricing for', 'cost of', 'get a quote']
        
# #         # Check for explicit pricing phrases
# #         if any(phrase in user_lower for phrase in pricing_phrases):
# #             return True
        
# #         # Check if they're asking about pricing (not just mentioning services)
# #         if any(kw in user_lower for kw in pricing_keywords):
# #             # Make sure it's a question about pricing, not just the word appearing
# #             if any(q in user_lower for q in ['?', 'what', 'how', 'tell me', 'want to know', 'need', 'looking for']):
# #                 # But NOT if they're just asking about services
# #                 if not any(sv in user_lower for sv in ['what services', 'what do you offer', 'tell me about', 'services you']):
# #                     return True
        
# #         return False
    
# #     def create_handoff_message(self, agent_name: str, reason: str = "pricing") -> str:
# #         timestamp = datetime.datetime.now().strftime("%I:%M %p")
        
# #         message = f"Thanks for your interest! I'm {agent_name}. 🤝\n\n"
        
# #         if reason == "pricing":
# #             message += "**Regarding pricing:** Every project is unique, and we want to give you an accurate quote based on your specific requirements.\n\n"
# #             message += "🔄 **Let me connect you with our pricing specialist** who can discuss your needs and provide a custom quote.\n\n"
        
# #         message += f"⏰ Transfer initiated at {timestamp}\n"
# #         message += "📞 A team member will be with you shortly!\n\n"
# #         message += "💡 *Feel free to share more details about your project in the meantime!*"
        
# #         print(f"🔄 HANDOFF: {reason} at {timestamp}")
        
# #         return message
    
# #     def process_user_input(self, user_input: str, conversation_history: list = None) -> dict:
# #         agent_info = self.agents[self.current_agent]
# #         agent_name = agent_info['name']
        
# #         # Update conversation memory
# #         self.conversation_memory.add_exchange(user_input, "")
        
# #         # Check for pricing (with better detection)
# #         if self.detect_pricing_request(user_input):
# #             return {
# #                 'response': self.create_handoff_message(agent_name, "pricing"),
# #                 'agent_name': agent_name,
# #                 'agent_title': agent_info['title'],
# #                 'handoff_triggered': True,
# #                 'handoff_reason': 'pricing_inquiry',
# #                 'confidence': 0.95,
# #                 'context_used': []
# #             }
        
# #         # Use RAG with conversation history
# #         if self.rag_enabled and self.rag_system and self.rag_system.is_ready():
# #             try:
# #                 print(f"\n🔍 Query: {user_input}")
# #                 print(f"📝 History: {len(conversation_history) if conversation_history else 0} messages")
                
# #                 rag_result = self.rag_system.get_rag_response(user_input, agent_name, conversation_history)
                
# #                 if rag_result['confidence'] > 0.10:
# #                     # Update memory with actual response
# #                     if conversation_history:
# #                         self.conversation_memory.history[-1]['bot'] = rag_result['response']
                    
# #                     return {
# #                         'response': rag_result['response'],
# #                         'agent_name': agent_name,
# #                         'agent_title': agent_info['title'],
# #                         'handoff_triggered': False,
# #                         'confidence': rag_result['confidence'],
# #                         'context_used': rag_result.get('context_used', [])
# #                     }
            
# #             except Exception as e:
# #                 print(f"❌ RAG error: {e}")
# #                 import traceback
# #                 traceback.print_exc()
        
# #         # Enhanced fallback with conversation context
# #         context_summary = self.conversation_memory.get_recent_context()
# #         fallback_response = self._get_contextual_fallback(user_input, agent_name, context_summary)
        
# #         # Update memory with fallback response
# #         if conversation_history:
# #             self.conversation_memory.history[-1]['bot'] = fallback_response['response']
        
# #         return fallback_response

# #     def _get_contextual_fallback(self, user_input: str, agent_name: str, context: dict) -> dict:
# #         """Context-aware fallback responses"""
# #         user_lower = user_input.lower()
# #         interested_service = context.get('interested_service')
        
# #         # If we know what service they're interested in, provide focused response
# #         if interested_service == 'web_development' and any(word in user_lower for word in ['website', 'web', 'site']):
# #             response = f"**Website Development** 🎨\n\nAs {agent_name}, I specialize in creating websites that drive business growth. We offer:\n\n• **Custom Design** - Unique, brand-reflecting designs\n• **E-Commerce Solutions** - Full online store development\n• **CMS Development** - WordPress, Custom CMS\n• **Web Applications** - Complex business systems\n• **Performance Optimization** - Fast loading speeds\n\nWe've built websites that increased client conversions by 300%. What specific features do you need?"
        
# #         elif interested_service == 'web_development' and any(word in user_lower for word in ['ecommerce', 'online store', 'shop']):
# #             response = f"**E-Commerce Development** 🛒\n\nPerfect! We build robust online stores with:\n\n• **Multi-platform** - Shopify, WooCommerce, Magento, Custom\n• **Payment Systems** - Stripe, PayPal, Square integration\n• **Inventory Management** - Real-time stock control\n• **Mobile Optimization** - Seamless mobile shopping\n• **Security** - SSL, PCI compliance\n\nOur e-commerce solutions typically deliver 200-500% sales growth. How many products will you be selling?"
        
# #         elif any(phrase in user_lower for phrase in ['services', 'what you offer', 'what do you do']):
# #             response = f"**TechCulture.ai Services Overview** 🚀\n\nI'm {agent_name}, and we provide end-to-end technology solutions:\n\n**🎯 Development Services:**\n• Website & E-Commerce Development\n• Mobile Apps (iOS & Android)\n• Custom Software (CRM, ERP, LMS)\n• API Development & Integration\n\n**📈 Growth Services:**\n• Digital Marketing & SEO\n• AI & Chatbot Solutions\n• Cloud & Security Services\n• Big Data Analytics\n\n**🏢 Industry Expertise:**\nWe serve 30+ industries including FinTech, Healthcare, Retail, Education, and more!\n\nWhich service would you like to explore first?"
        
# #         elif any(phrase in user_lower for phrase in ['mobile app', 'ios', 'android']):
# #             response = f"**Mobile App Development** 📱\n\nWe build native and cross-platform apps:\n\n• **Native iOS Apps** - Swift, Objective-C\n• **Native Android Apps** - Kotlin, Java  \n• **Cross-Platform Apps** - React Native, Flutter\n• **App Store Optimization** - Get more downloads\n• **Backend Integration** - APIs, databases, cloud services\n\nOur apps have been downloaded 1M+ times. What's your app idea?"
        
# #         else:
# #             # Generic but helpful response
# #             conv_summary = self.conversation_memory.get_conversation_summary()
# #             response = f"Hi! I'm {agent_name} from TechCulture.ai. {conv_summary}\n\nWe're a team of 50+ experts who've delivered 1000+ successful projects. We specialize in:\n\n• **Web & E-Commerce Development**\n• **Mobile Applications** \n• **Digital Marketing & SEO**\n• **Custom Business Software**\n• **AI & Technology Solutions**\n\nWhat specific help do you need with your project?"
        
# #         return {
# #             'response': response,
# #             'agent_name': agent_name,
# #             'agent_title': self.agents[self.current_agent]['title'],
# #             'handoff_triggered': False,
# #             'confidence': 0.4,
# #             'context_used': []
# #         }
    
# #     def save_feedback(self, user_question: str, bot_response: str, rating: str, context_used: list):
# #         agent_name = self.agents[self.current_agent]['name']
# #         self.trainer.save_conversation_exchange(
# #             user_question,
# #             bot_response,
# #             rating,
# #             agent_name,
# #             context_used
# #         )


# # def main():
# #     st.set_page_config(
# #         page_title="TechCulture.ai - GPT-2 Bot",
# #         page_icon="🚀",
# #         layout="wide"
# #     )
    
# #     st.title("🚀 TechCulture.ai - AI Sales Bot")
# #     st.markdown("### *GPT-2 Medium + Conversational RAG + Fine-tuning Support*")
    
# #     # Initialize
# #     if 'sales_bot' not in st.session_state:
# #         with st.spinner("🤖 Loading GPT-2 conversational model..."):
# #             st.session_state.sales_bot = HumanLikeSalesBot()
    
# #     if 'messages' not in st.session_state:
# #         agent = st.session_state.sales_bot.agents[st.session_state.sales_bot.current_agent]
# #         greeting = f"👋 Hi! I'm {agent['name']}, {agent['title']} at TechCulture.ai. We help businesses grow through technology - websites, apps, marketing, and SEO. What brings you here today?"
        
# #         st.session_state.messages = [{"role": "assistant", "content": greeting, "context": []}]
    
# #     if 'handoff_count' not in st.session_state:
# #         st.session_state.handoff_count = 0
    
# #     if 'feedback_given' not in st.session_state:
# #         st.session_state.feedback_given = set()
    
# #     # Layout
# #     col1, col2 = st.columns([3, 1])
    
# #     with col1:
# #         # Status
# #         rag_ready = st.session_state.sales_bot.rag_system and st.session_state.sales_bot.rag_system.is_ready()
# #         model_name = "GPT-2 Medium" if (rag_ready and st.session_state.sales_bot.rag_system.model_loaded) else "Manual"
        
# #         st.success(f"🤖 Model: {model_name} | 🔄 Handoffs: {st.session_state.handoff_count}")
        
# #         # Messages
# #         for idx, msg in enumerate(st.session_state.messages):
# #             with st.chat_message(msg["role"]):
# #                 st.markdown(msg["content"])
                
# #                 if msg.get("handoff"):
# #                     st.success("✅ Transferred to human")
                
# #                 # Feedback buttons
# #                 if msg["role"] == "assistant" and idx > 0 and idx not in st.session_state.feedback_given:
# #                     st.markdown("---")
# #                     col_a, col_b, col_c = st.columns(3)
                    
# #                     with col_a:
# #                         if st.button("👍 Good", key=f"g_{idx}"):
# #                             if idx > 0:
# #                                 uq = st.session_state.messages[idx-1]["content"]
# #                                 br = msg["content"]
# #                                 ctx = msg.get("context", [])
# #                                 st.session_state.sales_bot.save_feedback(uq, br, "good", ctx)
# #                                 st.session_state.feedback_given.add(idx)
# #                                 st.success("✅ Thanks!")
# #                                 time.sleep(0.5)
# #                                 st.rerun()
                    
# #                     with col_b:
# #                         if st.button("⭐ Excellent", key=f"e_{idx}"):
# #                             if idx > 0:
# #                                 uq = st.session_state.messages[idx-1]["content"]
# #                                 br = msg["content"]
# #                                 ctx = msg.get("context", [])
# #                                 st.session_state.sales_bot.save_feedback(uq, br, "excellent", ctx)
# #                                 st.session_state.feedback_given.add(idx)
# #                                 st.success("⭐ Will use for training!")
# #                                 time.sleep(0.5)
# #                                 st.rerun()
                    
# #                     with col_c:
# #                         if st.button("👎 Bad", key=f"b_{idx}"):
# #                             if idx > 0:
# #                                 uq = st.session_state.messages[idx-1]["content"]
# #                                 br = msg["content"]
# #                                 ctx = msg.get("context", [])
# #                                 st.session_state.sales_bot.save_feedback(uq, br, "bad", ctx)
# #                                 st.session_state.feedback_given.add(idx)
# #                                 st.warning("⚠️ Will improve!")
# #                                 time.sleep(0.5)
# #                                 st.rerun()
    
# #     with col2:
# #         st.markdown("### 🏢 TechCulture.ai")
# #         st.write("🤖 GPT-2 Medium")
# #         st.write("💬 Conversational")
# #         st.write("🎓 Trainable")
# #         st.write("🔍 RAG-Enhanced")
        
# #         st.markdown("---")
# #         st.markdown("### 📊 Stats")
# #         st.write(f"Messages: {len(st.session_state.messages)}")
# #         st.write(f"Handoffs: {st.session_state.handoff_count}")
# #         st.write(f"Feedback: {len(st.session_state.feedback_given)}")
        
# #         st.markdown("---")
        
# #         if st.button("📈 Training Data", use_container_width=True):
# #             stats = st.session_state.sales_bot.trainer.get_statistics()
# #             st.metric("Total", stats['total_conversations'])
# #             st.metric("Excellent", stats['excellent'])
# #             st.metric("Good", stats['good'])
        
# #         if st.button("🔄 New Chat", use_container_width=True):
# #             st.session_state.messages = [st.session_state.messages[0]]
# #             st.session_state.handoff_count = 0
# #             st.session_state.feedback_given = set()
# #             if st.session_state.sales_bot.rag_system:
# #                 st.session_state.sales_bot.rag_system.conversation_history = []
# #             st.rerun()
    
# #     # Chat input
# #     if prompt := st.chat_input("Ask me anything..."):
# #         st.session_state.messages.append({"role": "user", "content": prompt, "context": []})
        
# #         with st.chat_message("user"):
# #             st.markdown(prompt)
        
# #         with st.chat_message("assistant"):
# #             with st.spinner("🤔 Generating response..."):
# #                 # Pass conversation history to the bot
# #                 result = st.session_state.sales_bot.process_user_input(prompt, st.session_state.messages[:-1])
# #                 st.markdown(result['response'])
                
# #                 msg_data = {
# #                     "role": "assistant",
# #                     "content": result['response'],
# #                     "context": result.get('context_used', [])
# #                 }
                
# #                 if result.get('handoff_triggered'):
# #                     msg_data['handoff'] = True
# #                     st.session_state.handoff_count += 1
                
# #                 st.session_state.messages.append(msg_data)
        
# #         st.rerun()

# # if __name__ == "__main__":
# #     main()





import streamlit as st
import datetime
import time
import random
import os
import warnings
warnings.filterwarnings("ignore")

from techculture_bot_config import *
from conversation_utilities import *
from rag_system_gpt2 import ConversationalRAGSystem, parse_business_config_file
from conversation_trainer import ConversationTrainer

class HumanLikeSalesBot:
    def __init__(self):
        self.business_info = BUSINESS_CONFIG
        self.services = SERVICES_CONFIG
        self.agents = AGENTS_CONFIG
        
        self.current_agent = self.select_initial_agent()
        self.session_id = generate_session_id()
        
        self.analytics = ConversationAnalytics()
        self.conversation_memory = ConversationMemory()
        
        self.rag_enabled = RAG_CONFIG.get('enabled', True)
        self.rag_system = None
        
        # Initialize trainer
        mongo_uri = os.getenv('MONGODB_URI', MONGODB_CONFIG['uri'])
        mongo_db = os.getenv('MONGODB_DATABASE', MONGODB_CONFIG['database'])
        self.trainer = ConversationTrainer(mongo_uri, mongo_db)
        
        if self.rag_enabled:
            self.init_rag()
    
    def init_rag(self):
        """Initialize RAG with GPT-2"""
        try:
            print("🚀 Starting RAG with GPT-2...")
            
            mongo_uri = os.getenv('MONGODB_URI', MONGODB_CONFIG['uri'])
            mongo_db = os.getenv('MONGODB_DATABASE', MONGODB_CONFIG['database'])
            mongo_coll = os.getenv('MONGODB_COLLECTION', MONGODB_CONFIG['collection'])
            
            self.rag_system = ConversationalRAGSystem(mongo_uri, mongo_db, mongo_coll)
            
            business_data = parse_business_config_file('./company_context.txt')
            chunks = self.rag_system.create_knowledge_chunks(business_data, self.services)
            self.rag_system.load_knowledge_to_mongodb(chunks)
            
            print("✅ RAG ready!")
            
        except Exception as e:
            print(f"❌ RAG init failed: {e}")
            import traceback
            traceback.print_exc()
            self.rag_system = None
            self.rag_enabled = False
    
    def select_initial_agent(self):
        """Select a random initial sales agent"""
        return random.choice(list(self.agents.keys()))
    
    def detect_pricing_request(self, user_input: str) -> bool:
        """Better pricing detection - avoid false positives"""
        user_lower = user_input.lower().strip()
        
        # Must have pricing keyword AND be asking (not just mentioning)
        pricing_keywords = ['price', 'pricing', 'cost', 'quote', 'estimate', 'budget', 'fee', 'charge', 'pay', 'payment']
        pricing_phrases = ['how much', 'what does it cost', 'what is the price', 'pricing for', 'cost of', 'get a quote']
        
        # Check for explicit pricing phrases
        if any(phrase in user_lower for phrase in pricing_phrases):
            return True
        
        # Check if they're asking about pricing (not just mentioning services)
        if any(kw in user_lower for kw in pricing_keywords):
            # Make sure it's a question about pricing, not just the word appearing
            if any(q in user_lower for q in ['?', 'what', 'how', 'tell me', 'want to know', 'need', 'looking for']):
                # But NOT if they're just asking about services
                if not any(sv in user_lower for sv in ['what services', 'what do you offer', 'tell me about', 'services you']):
                    return True
        
        return False
    
    def create_handoff_message(self, agent_name: str, reason: str = "pricing") -> str:
        timestamp = datetime.now().strftime("%I:%M %p")
        
        message = f"Thanks for your interest! I'm {agent_name}. 🤝\n\n"
        
        if reason == "pricing":
            message += "**Regarding pricing:** Every project is unique, and we want to give you an accurate quote based on your specific requirements.\n\n"
            message += "🔄 **Let me connect you with our pricing specialist** who can discuss your needs and provide a custom quote.\n\n"
        
        message += f"⏰ Transfer initiated at {timestamp}\n"
        message += "📞 A team member will be with you shortly!\n\n"
        message += "💡 *Feel free to share more details about your project in the meantime!*"
        
        print(f"🔄 HANDOFF: {reason} at {timestamp}")
        
        return message
    
    def create_out_of_context_message(self, agent_name: str) -> str:
        """Create message for out-of-context questions"""
        return f"I understand your question, but I specialize in technology services at TechCulture.ai. 🛠️\n\n" \
               f"We provide custom software development, websites, mobile apps, and digital solutions for businesses. " \
               f"If you need help with technology projects, digital transformation, or building software platforms, " \
               f"I'd be excited to assist you!\n\n" \
               f"What type of technology challenge can I help you solve today?"
    
    def detect_out_of_context(self, user_input: str) -> bool:
        """Detect questions outside our service scope"""
        user_lower = user_input.lower().strip()
        
        out_of_context_keywords = [
            'buy', 'purchase', 'sell', 'shop', 'store', 'product', 'iphone', 
            'smartphone', 'laptop', 'computer', 'hardware', 'device', 'sell me',
            'how to buy', 'where to buy', 'price of', 'cost of', 'weather',
            'news', 'sports', 'cooking', 'health', 'medicine', 'legal'
        ]
        
        return any(keyword in user_lower for keyword in out_of_context_keywords)
    
    def process_user_input(self, user_input: str, conversation_history: list = None) -> dict:
        agent_info = self.agents[self.current_agent]
        agent_name = agent_info['name']
        
        # Update conversation memory
        self.conversation_memory.add_exchange(user_input, "")
        
        # Check for out-of-context questions first
        if self.detect_out_of_context(user_input):
            return {
                'response': self.create_out_of_context_message(agent_name),
                'agent_name': agent_name,
                'agent_title': agent_info['title'],
                'handoff_triggered': False,
                'confidence': 0.8,
                'context_used': []
            }
        
        # Check for pricing (with better detection)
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
        
        # Use RAG with conversation history
        if self.rag_enabled and self.rag_system and self.rag_system.is_ready():
            try:
                print(f"\n🔍 Query: {user_input}")
                print(f"📝 History: {len(conversation_history) if conversation_history else 0} messages")
                
                rag_result = self.rag_system.get_rag_response(user_input, agent_name, conversation_history)
                
                if rag_result['confidence'] > 0.10:
                    # Update memory with actual response
                    if conversation_history:
                        self.conversation_memory.history[-1]['bot'] = rag_result['response']
                    
                    return {
                        'response': rag_result['response'],
                        'agent_name': agent_name,
                        'agent_title': agent_info['title'],
                        'handoff_triggered': False,
                        'confidence': rag_result['confidence'],
                        'context_used': rag_result.get('context_used', [])
                    }
            
            except Exception as e:
                print(f"❌ RAG error: {e}")
                import traceback
                traceback.print_exc()
        
        # Enhanced fallback with conversation context
        context_summary = self.conversation_memory.get_recent_context()
        fallback_response = self._get_contextual_fallback(user_input, agent_name, context_summary)
        
        # Update memory with fallback response
        if conversation_history:
            self.conversation_memory.history[-1]['bot'] = fallback_response['response']
        
        return fallback_response

    def _get_contextual_fallback(self, user_input: str, agent_name: str, context: dict) -> dict:
        """Context-aware fallback responses"""
        user_lower = user_input.lower()
        interested_service = context.get('interested_service')
        
        # If we know what service they're interested in, provide focused response
        if interested_service == 'web_development' and any(word in user_lower for word in ['website', 'web', 'site']):
            response = f"**Website Development** 🎨\n\nAs {agent_name}, I specialize in creating websites that drive business growth. We offer:\n\n• **Custom Design** - Unique, brand-reflecting designs\n• **E-Commerce Solutions** - Full online store development\n• **CMS Development** - WordPress, Custom CMS\n• **Web Applications** - Complex business systems\n• **Performance Optimization** - Fast loading speeds\n\nWe've built websites that increased client conversions by 300%. What specific features do you need?"
        
        elif interested_service == 'web_development' and any(word in user_lower for word in ['ecommerce', 'online store', 'shop']):
            response = f"**E-Commerce Development** 🛒\n\nPerfect! We build robust online stores with:\n\n• **Multi-platform** - Shopify, WooCommerce, Magento, Custom\n• **Payment Systems** - Stripe, PayPal, Square integration\n• **Inventory Management** - Real-time stock control\n• **Mobile Optimization** - Seamless mobile shopping\n• **Security** - SSL, PCI compliance\n\nOur e-commerce solutions typically deliver 200-500% sales growth. How many products will you be selling?"
        
        elif any(phrase in user_lower for phrase in ['services', 'what you offer', 'what do you do']):
            response = f"**TechCulture.ai Services Overview** 🚀\n\nI'm {agent_name}, and we provide end-to-end technology solutions:\n\n**🎯 Development Services:**\n• Website & E-Commerce Development\n• Mobile Apps (iOS & Android)\n• Custom Software (CRM, ERP, LMS)\n• API Development & Integration\n\n**📈 Growth Services:**\n• Digital Marketing & SEO\n• AI & Chatbot Solutions\n• Cloud & Security Services\n• Big Data Analytics\n\n**🏢 Industry Expertise:**\nWe serve 30+ industries including FinTech, Healthcare, Retail, Education, and more!\n\nWhich service would you like to explore first?"
        
        elif any(phrase in user_lower for phrase in ['mobile app', 'ios', 'android']):
            response = f"**Mobile App Development** 📱\n\nWe build native and cross-platform apps:\n\n• **Native iOS Apps** - Swift, Objective-C\n• **Native Android Apps** - Kotlin, Java\n• **Cross-Platform Apps** - React Native, Flutter\n• **App Store Optimization** - Get more downloads\n• **Backend Integration** - APIs, databases, cloud services\n\nOur apps have been downloaded 1M+ times. What's your app idea?"
        
        else:
            # Generic but helpful response
            conv_summary = self.conversation_memory.get_conversation_summary()
            response = f"Hi! I'm {agent_name} from TechCulture.ai. {conv_summary}\n\nWe're a team of 50+ experts who've delivered 1000+ successful projects. We specialize in:\n\n• **Web & E-Commerce Development**\n• **Mobile Applications** \n• **Digital Marketing & SEO**\n• **Custom Business Software**\n• **AI & Technology Solutions**\n\nWhat specific help do you need with your project?"
        
        return {
            'response': response,
            'agent_name': agent_name,
            'agent_title': self.agents[self.current_agent]['title'],
            'handoff_triggered': False,
            'confidence': 0.4,
            'context_used': []
        }
    
    def save_feedback(self, user_question: str, bot_response: str, rating: str, context_used: list):
        agent_name = self.agents[self.current_agent]['name']
        self.trainer.save_conversation_exchange(
            user_question,
            bot_response,
            rating,
            agent_name,
            context_used
        )


def main():
    st.set_page_config(
        page_title="TechCulture.ai - GPT-2 Bot",
        page_icon="🚀",
        layout="wide"
    )
    
    st.title("🚀 TechCulture.ai - AI Sales Bot")
    st.markdown("### *GPT-2 Medium + Conversational RAG + Fine-tuning Support*")
    
    # Initialize
    if 'sales_bot' not in st.session_state:
        with st.spinner("🤖 Loading GPT-2 conversational model..."):
            from enhanced_sales_bot import EnhancedSalesBot
            st.session_state.sales_bot = EnhancedSalesBot()
            # st.session_state.sales_bot = HumanLikeSalesBot()
    
    if 'messages' not in st.session_state:
        agent = st.session_state.sales_bot.agents[st.session_state.sales_bot.current_agent]
        greeting = f"👋 Hi! I'm {agent['name']}, {agent['title']} at TechCulture.ai. We help businesses grow through technology - websites, apps, marketing, and SEO. What brings you here today?"
        
        st.session_state.messages = [{"role": "assistant", "content": greeting, "context": []}]
    
    if 'handoff_count' not in st.session_state:
        st.session_state.handoff_count = 0
    
    if 'feedback_given' not in st.session_state:
        st.session_state.feedback_given = set()
    
    # Layout
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Status
        rag_ready = st.session_state.sales_bot.rag_system and st.session_state.sales_bot.rag_system.is_ready()
        model_name = "GPT-2 Medium" if (rag_ready and st.session_state.sales_bot.rag_system.model_loaded) else "Manual"
        
        st.success(f"🤖 Model: {model_name} | 🔄 Handoffs: {st.session_state.handoff_count}")
        
        # Messages
        for idx, msg in enumerate(st.session_state.messages):
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                
                if msg.get("handoff"):
                    st.success("✅ Transferred to human")
                
                # Feedback buttons
                if msg["role"] == "assistant" and idx > 0 and idx not in st.session_state.feedback_given:
                    st.markdown("---")
                    col_a, col_b, col_c = st.columns(3)
                    
                    with col_a:
                        if st.button("👍 Good", key=f"g_{idx}"):
                            if idx > 0:
                                uq = st.session_state.messages[idx-1]["content"]
                                br = msg["content"]
                                ctx = msg.get("context", [])
                                st.session_state.sales_bot.save_feedback(uq, br, "good", ctx)
                                st.session_state.feedback_given.add(idx)
                                st.success("✅ Thanks!")
                                time.sleep(0.5)
                                st.rerun()
                    
                    with col_b:
                        if st.button("⭐ Excellent", key=f"e_{idx}"):
                            if idx > 0:
                                uq = st.session_state.messages[idx-1]["content"]
                                br = msg["content"]
                                ctx = msg.get("context", [])
                                st.session_state.sales_bot.save_feedback(uq, br, "excellent", ctx)
                                st.session_state.feedback_given.add(idx)
                                st.success("⭐ Will use for training!")
                                time.sleep(0.5)
                                st.rerun()
                    
                    with col_c:
                        if st.button("👎 Bad", key=f"b_{idx}"):
                            if idx > 0:
                                uq = st.session_state.messages[idx-1]["content"]
                                br = msg["content"]
                                ctx = msg.get("context", [])
                                st.session_state.sales_bot.save_feedback(uq, br, "bad", ctx)
                                st.session_state.feedback_given.add(idx)
                                st.warning("⚠️ Will improve!")
                                time.sleep(0.5)
                                st.rerun()
    
    with col2:
        st.markdown("### 🏢 TechCulture.ai")
        st.write("🤖 GPT-2 Medium")
        st.write("💬 Conversational")
        st.write("🎓 Trainable")
        st.write("🔍 RAG-Enhanced")
        
        st.markdown("---")
        st.markdown("### 📊 Stats")
        st.write(f"Messages: {len(st.session_state.messages)}")
        st.write(f"Handoffs: {st.session_state.handoff_count}")
        st.write(f"Feedback: {len(st.session_state.feedback_given)}")
        
        st.markdown("---")
        
        if st.button("📈 Training Data", use_container_width=True):
            stats = st.session_state.sales_bot.trainer.get_statistics()
            st.metric("Total", stats['total_conversations'])
            st.metric("Excellent", stats['excellent'])
            st.metric("Good", stats['good'])
        
        if st.button("🔄 New Chat", use_container_width=True):
            st.session_state.messages = [st.session_state.messages[0]]
            st.session_state.handoff_count = 0
            st.session_state.feedback_given = set()
            if st.session_state.sales_bot.rag_system:
                st.session_state.sales_bot.rag_system.conversation_history = []
            st.rerun()
    
    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        st.session_state.messages.append({"role": "user", "content": prompt, "context": []})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            with st.spinner("🤔 Generating response..."):
                # Pass conversation history to the bot
                result = st.session_state.sales_bot.process_user_input(prompt, st.session_state.messages[:-1])
                st.markdown(result['response'])
                
                msg_data = {
                    "role": "assistant",
                    "content": result['response'],
                    "context": result.get('context_used', [])
                }
                
                if result.get('handoff_triggered'):
                    msg_data['handoff'] = True
                    st.session_state.handoff_count += 1
                
                st.session_state.messages.append(msg_data)
        
        st.rerun()

if __name__ == "__main__":
    main()