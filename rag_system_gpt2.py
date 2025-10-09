"""
RAG System with GPT-2 Medium for Conversational Responses
Better than Flan-T5 for dialogue, supports fine-tuning
"""

import json
import os
import numpy as np
from typing import List, Dict, Any, Optional
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer
import warnings
warnings.filterwarnings("ignore")

try:
    from transformers import GPT2LMHeadModel, GPT2Tokenizer, AutoModelForCausalLM, AutoTokenizer
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("⚠️ Transformers not available")

class ConversationalRAGSystem:
    def __init__(self, mongodb_uri: str, db_name: str, collection_name: str):
        """Initialize RAG with GPT-2 for better conversations"""
        print("🚀 Initializing Conversational RAG System...")
        
        # Load company context
        self.company_context = self.load_company_context()
        
        # MongoDB
        self.client = None
        self.db = None
        self.collection = None
        
        try:
            self.client = MongoClient(mongodb_uri, serverSelectionTimeoutMS=5000)
            self.client.server_info()
            self.db = self.client[db_name]
            self.collection = self.db[collection_name]
            print(f"✅ MongoDB connected")
        except Exception as e:
            print(f"❌ MongoDB failed: {e}")
        
        # Embedding model
        self.embedder = None
        try:
            print("📥 Loading embedding model...")
            self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
            print("✅ Embedding model ready")
        except Exception as e:
            print(f"❌ Embedding failed: {e}")
        
        # Load GPT-2 Medium (better for conversations)
        self.tokenizer = None
        self.model = None
        self.model_loaded = False
        
        if TRANSFORMERS_AVAILABLE:
            self.load_gpt2_model()
        
        self.knowledge_loaded = False
        self.conversation_history = []
    
    def load_company_context(self) -> str:
        """Load company personality"""
        try:
            with open('company_context.txt', 'r', encoding='utf-8') as f:
                content = f.read()
            
            summary = """TechCulture.ai: Professional technology company, 50+ experts, 500+ clients, 1000+ projects since 2020.
Services: Web Development, Mobile Apps, Digital Marketing, SEO.
Style: Friendly, helpful, specific, consultative. Always provide detailed answers with benefits and examples."""
            
            return summary
        except:
            return "TechCulture.ai offers web development, mobile apps, digital marketing, and SEO services."
    
    # def load_gpt2_model(self):
    #     """Load GPT-2 Medium for conversational generation"""
    #     try:
    #         print("🤖 Loading Fine-tuned GPT-2 Model...")
            
    #         model_name = "./finetuned_gpt2"  # Your fine-tuned model
            
    #         self.tokenizer = GPT2Tokenizer.from_pretrained(model_name)
    #         self.model = GPT2LMHeadModel.from_pretrained(model_name)
            
    #         # Set padding token
    #         self.tokenizer.pad_token = self.tokenizer.eos_token
    #         self.model.config.pad_token_id = self.tokenizer.eos_token_id
            
    #         if torch.cuda.is_available():
    #             self.model = self.model.cuda()
    #             print(f"✅ GPT-2 Medium loaded on GPU")
    #         else:
    #             print("✅ GPT-2 Medium loaded on CPU")
            
    #         self.model_loaded = True
    #         print("✅ Model ready for conversations!")
            
    #     except Exception as e:
    #         print(f"❌ GPT-2 loading failed: {e}")
    #         self.model_loaded = False
    
    def load_gpt2_model(self):
        """Load Fine-tuned GPT-2 Model for conversational generation"""
        try:
            print("🤖 Loading Fine-tuned GPT-2 Model...")
            
            # Use the fine-tuned model
            model_path = "./finetuned_gpt2"
            
            if os.path.exists(model_path):
                self.tokenizer = GPT2Tokenizer.from_pretrained(model_path)
                self.model = GPT2LMHeadModel.from_pretrained(model_path)
                print("✅ Loaded fine-tuned GPT-2 model")
            else:
                # Fallback to pre-trained
                self.tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
                self.model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
                print("⚠️ Using pre-trained GPT-2 (fine-tuned model not found)")
            
            # Set padding token
            self.tokenizer.pad_token = self.tokenizer.eos_token
            self.model.config.pad_token_id = self.tokenizer.eos_token_id
            
            if torch.cuda.is_available():
                self.model = self.model.cuda()
                print(f"✅ Model loaded on GPU")
            else:
                print("✅ Model loaded on CPU")
            
            self.model_loaded = True
            print("✅ Model ready for conversations!")
            
        except Exception as e:
            print(f"❌ Model loading failed: {e}")
            self.model_loaded = False



    def is_ready(self) -> bool:
        return (self.collection is not None and 
                self.embedder is not None and 
                self.model_loaded)
    
    def create_knowledge_chunks(self, business_config: dict, services_config: dict) -> List[Dict]:
        """Create knowledge chunks"""
        chunks = []
        
        company_name = business_config.get('COMPANY_NAME', 'Your Technology Solutions Company')
        tagline = business_config.get('TAGLINE', '')
        
        # Company overview
        chunks.append({
            'content': f"{company_name} is {tagline}. We are a leading technology solutions company with 50+ experts, 500+ satisfied clients, and 1000+ completed projects since 2020.",
            'type': 'company_overview',
            'metadata': {'priority': 'high'}
        })
        
        # Collect services
        all_services = set()
        
        # From business_config.txt
        for service in business_config.get('SERVICES', []):
            service_name = service.get('name', '').strip()
            if service_name:
                all_services.add(service_name)
                features = service.get('features', [])
                
                if features:
                    features_text = ". ".join(features[:6])
                    chunks.append({
                        'content': f"Our {service_name} service includes: {features_text}",
                        'type': 'service_features',
                        'metadata': {'service': service_name}
                    })
        
        # From services_config
        for service_key, service_data in services_config.items():
            name = service_data.get('name', '')
            if name:
                all_services.add(name)
            
            tagline_srv = service_data.get('tagline', '')
            description = service_data.get('description', '')
            
            # Main description
            chunks.append({
                'content': f"{name}: {tagline_srv}. {description}",
                'type': 'service_detailed',
                'metadata': {'service': name, 'key': service_key}
            })
            
            # Features
            features = service_data.get('features', [])
            if features:
                features_list = ". ".join(features[:8])
                chunks.append({
                    'content': f"{name} provides: {features_list}",
                    'type': 'service_capabilities',
                    'metadata': {'service': name}
                })
            
            # Technologies
            techs = service_data.get('technologies', [])
            if techs:
                chunks.append({
                    'content': f"For {name}, we use: {', '.join(techs)}. These technologies ensure high performance and scalability.",
                    'type': 'technologies',
                    'metadata': {'service': name}
                })
            
            # Timeline
            timeline = service_data.get('timeline', '')
            if timeline:
                chunks.append({
                    'content': f"{name} projects typically take {timeline}.",
                    'type': 'timeline',
                    'metadata': {'service': name}
                })
            
            # Success stories
            for highlight in service_data.get('portfolio_highlights', []):
                chunks.append({
                    'content': f"{name} success: {highlight}",
                    'type': 'portfolio',
                    'metadata': {'service': name}
                })
        
        # Complete services list
        services_list = sorted(list(all_services))
        chunks.append({
            'content': f"TechCulture.ai offers these services: {', '.join(services_list)}. We provide end-to-end solutions in all areas.",
            'type': 'services_list',
            'metadata': {'priority': 'highest'}
        })
        
        print(f"📦 Created {len(chunks)} knowledge chunks")
        return chunks
    
    def load_knowledge_to_mongodb(self, chunks: List[Dict]):
        """Load to MongoDB"""
        if  self.collection is None or not self.embedder:
            return False
        
        print(f"📚 Loading {len(chunks)} chunks...")
        
        try:
            self.collection.delete_many({})
            
            for idx, chunk in enumerate(chunks):
                embedding = self.embedder.encode(chunk['content']).tolist()
                
                doc = {
                    'content': chunk['content'],
                    'type': chunk['type'],
                    'metadata': chunk['metadata'],
                    'embedding': embedding
                }
                
                self.collection.insert_one(doc)
                
                if (idx + 1) % 20 == 0:
                    print(f"  ⏳ {idx + 1}/{len(chunks)}...")
            
            print(f"✅ Loaded {len(chunks)} chunks")
            self.knowledge_loaded = True
            return True
            
        except Exception as e:
            print(f"❌ Loading failed: {e}")
            return False
    
    def search_knowledge(self, query: str, top_k: int = 6) -> List[Dict]:
        """Semantic search"""
        if self.collection is None or not self.embedder:
            return []
        
        try:
            query_embedding = self.embedder.encode(query).tolist()
            all_docs = list(self.collection.find({}, {'_id': 0}))
            
            if not all_docs:
                return []
            
            similarities = []
            for doc in all_docs:
                score = self._cosine_similarity(query_embedding, doc['embedding'])
                
                # Boost priorities
                priority = doc.get('metadata', {}).get('priority', 'normal')
                if priority == 'highest':
                    score *= 1.25
                elif priority == 'high':
                    score *= 1.1
                
                similarities.append({
                    'content': doc['content'],
                    'type': doc['type'],
                    'metadata': doc['metadata'],
                    'score': score
                })
            
            similarities.sort(key=lambda x: x['score'], reverse=True)
            
            print(f"🔍 '{query[:50]}' -> Top score: {similarities[0]['score']:.3f}")
            
            return similarities[:top_k]
        
        except Exception as e:
            print(f"❌ Search error: {e}")
            return []
    
    def _cosine_similarity(self, v1: List[float], v2: List[float]) -> float:
        a = np.array(v1)
        b = np.array(v2)
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-10))
    
#     def generate_with_gpt2(self, query: str, context_items: List[Dict], agent_name: str) -> str:
#         """Generate conversational response with GPT-2"""
#         if not self.model_loaded:
#             return self._manual_response(query, context_items, agent_name)
        
#         try:
#             # Build context
#             context_texts = [item['content'] for item in context_items[:4]]
#             context_str = " ".join(context_texts)[:400]  # Limit context length
            
#             # Create prompt for GPT-2 (conversational format)
#             prompt = f"""The following is a conversation with {agent_name}, a helpful sales assistant at TechCulture.ai.

# Company Info: {self.company_context[:200]}

# Knowledge: {context_str}

# Customer: {query}
# {agent_name}:"""

#             # Tokenize
#             inputs = self.tokenizer(
#                 prompt,
#                 return_tensors="pt",
#                 max_length=512,
#                 truncation=True
#             )
            
#             if torch.cuda.is_available():
#                 inputs = {k: v.cuda() for k, v in inputs.items()}
            
#             # Generate
#             with torch.no_grad():
#                 outputs = self.model.generate(
#                     **inputs,
#                     max_length=inputs['input_ids'].shape[1] + 120,
#                     min_length=inputs['input_ids'].shape[1] + 30,
#                     temperature=0.8,
#                     top_p=0.92,
#                     top_k=50,
#                     do_sample=True,
#                     no_repeat_ngram_size=3,
#                     repetition_penalty=1.2,
#                     pad_token_id=self.tokenizer.eos_token_id,
#                     eos_token_id=self.tokenizer.eos_token_id
#                 )
            
#             # Decode
#             generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
#             # Extract only the assistant's response
#             if f"{agent_name}:" in generated_text:
#                 response = generated_text.split(f"{agent_name}:")[-1].strip()
#             else:
#                 response = generated_text[len(prompt):].strip()
            
#             # Clean up response
#             response = response.split("Customer:")[0].strip()  # Remove if it generated next turn
#             response = response.split("\n")[0].strip()  # Take first paragraph
            
#             # Validate
#             if len(response) < 20 or len(response) > 500:
#                 print(f"⚠️ GPT-2 response invalid length: {len(response)}")
#                 return self._manual_response(query, context_items, agent_name)
            
#             # Check if it's asking a question back (bad)
#             if response.count('?') > 2 or response.lower().startswith(('what', 'how', 'can you', 'do you')):
#                 print("⚠️ GPT-2 generated question instead of answer")
#                 return self._manual_response(query, context_items, agent_name)
            
#             return response
        
#         except Exception as e:
#             print(f"❌ GPT-2 error: {e}")
#             return self._manual_response(query, context_items, agent_name)
    


    def generate_with_gpt2(self, query: str, context_items: List[Dict], agent_name: str, history_context: str = "") -> str:
        """Generate conversational response with GPT-2"""
        if not self.model_loaded:
            return self._manual_response(query, context_items, agent_name)
        
        try:
            # Build context
            context_texts = [item['content'] for item in context_items[:4]]
            context_str = " ".join(context_texts)[:400]  # Limit context length
            
            # Create prompt for GPT-2 (conversational format)
            prompt = f"""The following is a conversation with {agent_name}, a helpful sales assistant at TechCulture.ai.

    Company Info: {self.company_context[:200]}

    Knowledge: {context_str}

    {history_context}Customer: {query}
    {agent_name}:"""

            # Tokenize
            inputs = self.tokenizer(
                prompt,
                return_tensors="pt",
                max_length=512,
                truncation=True
            )
            
            if torch.cuda.is_available():
                inputs = {k: v.cuda() for k, v in inputs.items()}
            
            # Generate
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_length=inputs['input_ids'].shape[1] + 120,
                    min_length=inputs['input_ids'].shape[1] + 30,
                    temperature=0.8,
                    top_p=0.92,
                    top_k=50,
                    do_sample=True,
                    no_repeat_ngram_size=3,
                    repetition_penalty=1.2,
                    pad_token_id=self.tokenizer.eos_token_id,
                    eos_token_id=self.tokenizer.eos_token_id
                )
            
            # Decode
            generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Extract only the assistant's response
            if f"{agent_name}:" in generated_text:
                response = generated_text.split(f"{agent_name}:")[-1].strip()
            else:
                response = generated_text[len(prompt):].strip()
            
            # Clean up response
            response = response.split("Customer:")[0].strip()  # Remove if it generated next turn
            response = response.split("\n")[0].strip()  # Take first paragraph
            
            # Validate
            if len(response) < 20 or len(response) > 500:
                print(f"⚠️ GPT-2 response invalid length: {len(response)}")
                return self._manual_response(query, context_items, agent_name)
            
            # Check if it's asking a question back (bad)
            if response.count('?') > 2 or response.lower().startswith(('what', 'how', 'can you', 'do you')):
                print("⚠️ GPT-2 generated question instead of answer")
                return self._manual_response(query, context_items, agent_name)
            
            return response
        
        except Exception as e:
            print(f"❌ GPT-2 error: {e}")
            return self._manual_response(query, context_items, agent_name)




    # def _manual_response(self, query: str, context_items: List[Dict], agent_name: str) -> str:
    #     """Manual response builder (high quality fallback)"""
    #     if not context_items:
    #         return f"Hi! I'm {agent_name} from TechCulture.ai. We're a technology company with 50+ experts offering:\n\n• **Web Development** - Custom websites and web applications\n• **Mobile Apps** - Native iOS and Android development\n• **Digital Marketing** - ROI-driven campaigns and social media\n• **SEO Services** - Get your business found on Google\n\nWe've completed 1000+ projects for 500+ satisfied clients since 2020. What would you like to know more about?"
        
    #     query_lower = query.lower()
        
    #     # Services overview
    #     if any(phrase in query_lower for phrase in [
    #         'what services', 'what do you offer', 'services you offer',
    #         'what you do', 'tell me about services', 'what are your services',
    #         'services', 'what can you', 'offer'
    #     ]):
    #         # Check for specific service
    #         specific_service = None
    #         for item in context_items:
    #             svc = item.get('metadata', {}).get('service', '')
    #             if svc and svc.lower() in query_lower:
    #                 specific_service = svc
    #                 break
            
    #         if specific_service:
    #             # Specific service response
    #             svc_items = [i for i in context_items if i.get('metadata', {}).get('service') == specific_service]
                
    #             response = f"Great question about **{specific_service}**!\n\n"
                
    #             # Find main description
    #             for item in svc_items:
    #                 if item['type'] == 'service_detailed':
    #                     response += f"{item['content']}\n\n"
    #                     break
                
    #             # Add capabilities
    #             for item in svc_items:
    #                 if item['type'] in ['service_capabilities', 'service_features']:
    #                     content = item['content']
    #                     if ':' in content:
    #                         content = content.split(':', 1)[1].strip()
    #                     response += f"**What we provide:** {content}\n\n"
    #                     break
                
    #             # Add tech if relevant
    #             if any(word in query_lower for word in ['tech', 'technology', 'tools', 'use']):
    #                 for item in svc_items:
    #                     if item['type'] == 'technologies':
    #                         response += f"{item['content']}\n\n"
    #                         break
                
    #             # Add success story
    #             for item in svc_items:
    #                 if item['type'] == 'portfolio':
    #                     story = item['content']
    #                     if 'success:' in story:
    #                         story = story.split('success:', 1)[1].strip()
    #                     response += f"**Client success:** {story}\n\n"
    #                     break
                
    #             response += f"Would you like to know more about {specific_service}, or explore another service?"
                
    #             return response
            
    #         # General services list
    #         services_item = next((i for i in context_items if i['type'] == 'services_list'), None)
            
    #         if services_item:
    #             response = "At **TechCulture.ai**, we offer comprehensive technology solutions:\n\n"
                
    #             # Get detailed services
    #             service_details = {}
    #             for item in context_items:
    #                 if item['type'] == 'service_detailed':
    #                     svc = item.get('metadata', {}).get('service', '')
    #                     if svc and svc not in service_details:
    #                         desc = item['content']
    #                         if ':' in desc:
    #                             desc = desc.split(':', 1)[1].strip()
    #                         service_details[svc] = desc.split('.')[0] + '.'
                
    #             # List services
    #             for idx, (svc, desc) in enumerate(list(service_details.items())[:4], 1):
    #                 response += f"**{idx}. {svc}**\n{desc}\n\n"
                
    #             response += "📊 **Our track record:** 1000+ projects | 500+ clients | 95% satisfaction rate\n\n"
    #             response += "Which service interests you most? I'd love to share more details!"
                
    #             return response
        
    #     # Default: use best match
    #     best = context_items[0]
    #     content = best['content']
        
    #     return f"{content}\n\nWould you like more specific information about this?"
    

    def _manual_response(self, query: str, context_items: List[Dict], agent_name: str) -> str:
        """Manual response builder (high quality fallback)"""
        
        query_lower = query.lower()
        
        # Detect out-of-context questions
        out_of_context_keywords = [
            'buy', 'purchase', 'sell', 'shop', 'store', 'product', 'iphone', 
            'smartphone', 'laptop', 'computer', 'hardware', 'device'
        ]
        
        if any(keyword in query_lower for keyword in out_of_context_keywords):
            return f"I understand you're asking about products, but I specialize in technology services at TechCulture.ai. 🛠️\n\nWe provide custom software development, websites, apps, and digital solutions. If you need to build a technology product or platform for your business, I'd be happy to help! What type of project are you considering?"
        
        if not context_items:
            return f"Hi! I'm {agent_name} from TechCulture.ai. We're a technology company with 50+ experts offering:\n\n• **Web Development** - Custom websites and web applications\n• **Mobile Apps** - Native iOS and Android development\n• **Digital Marketing** - ROI-driven campaigns and social media\n• **SEO Services** - Get your business found on Google\n\nWe've completed 1000+ projects for 500+ satisfied clients since 2020. What would you like to know more about?"
        
        # Rest of your existing _manual_response code...
        query_lower = query.lower()
        
        # Services overview
        if any(phrase in query_lower for phrase in [
            'what services', 'what do you offer', 'services you offer',
            'what you do', 'tell me about services', 'what are your services',
            'services', 'what can you', 'offer'
        ]):
            # Check for specific service
            specific_service = None
            for item in context_items:
                svc = item.get('metadata', {}).get('service', '')
                if svc and svc.lower() in query_lower:
                    specific_service = svc
                    break
            
            if specific_service:
                # Specific service response
                svc_items = [i for i in context_items if i.get('metadata', {}).get('service') == specific_service]
                
                response = f"Great question about **{specific_service}**!\n\n"
                
                # Find main description
                for item in svc_items:
                    if item['type'] == 'service_detailed':
                        response += f"{item['content']}\n\n"
                        break
                
                # Add capabilities
                for item in svc_items:
                    if item['type'] in ['service_capabilities', 'service_features']:
                        content = item['content']
                        if ':' in content:
                            content = content.split(':', 1)[1].strip()
                        response += f"**What we provide:** {content}\n\n"
                        break
                
                # Add tech if relevant
                if any(word in query_lower for word in ['tech', 'technology', 'tools', 'use']):
                    for item in svc_items:
                        if item['type'] == 'technologies':
                            response += f"{item['content']}\n\n"
                            break
                
                # Add success story
                for item in svc_items:
                    if item['type'] == 'portfolio':
                        story = item['content']
                        if 'success:' in story:
                            story = story.split('success:', 1)[1].strip()
                        response += f"**Client success:** {story}\n\n"
                        break
                
                response += f"Would you like to know more about {specific_service}, or explore another service?"
                
                return response
            
            # General services list
            services_item = next((i for i in context_items if i['type'] == 'services_list'), None)
            
            if services_item:
                response = "At **TechCulture.ai**, we offer comprehensive technology solutions:\n\n"
                
                # Get detailed services
                service_details = {}
                for item in context_items:
                    if item['type'] == 'service_detailed':
                        svc = item.get('metadata', {}).get('service', '')
                        if svc and svc not in service_details:
                            desc = item['content']
                            if ':' in desc:
                                desc = desc.split(':', 1)[1].strip()
                            service_details[svc] = desc.split('.')[0] + '.'
                
                # List services
                for idx, (svc, desc) in enumerate(list(service_details.items())[:4], 1):
                    response += f"**{idx}. {svc}**\n{desc}\n\n"
                
                response += "📊 **Our track record:** 1000+ projects | 500+ clients | 95% satisfaction rate\n\n"
                response += "Which service interests you most? I'd love to share more details!"
                
                return response
        
        # Default: use best match
        best = context_items[0]
        content = best['content']
        
        return f"{content}\n\nWould you like more specific information about this?"



    # def get_rag_response(self, query: str, agent_name: str = "Assistant") -> Dict[str, Any]:
    #     """Main RAG pipeline"""
        
    #     if not self.is_ready():
    #         return {
    #             'response': f"Hi! I'm {agent_name}. My system is initializing, please wait a moment.",
    #             'context_used': [],
    #             'confidence': 0.0
    #         }
        
    #     # Search
    #     results = self.search_knowledge(query, top_k=6)
        
    #     if not results or results[0]['score'] < 0.1:
    #         return {
    #             'response': f"Hi! I'm {agent_name} from TechCulture.ai. We're a technology company offering Web Development, Mobile Apps, Digital Marketing, and SEO services. We've helped 500+ clients grow their businesses since 2020. What specific information can I provide?",
    #             'context_used': [],
    #             'confidence': 0.0
    #         }
        
    #     # Generate response
    #     response = self.generate_with_gpt2(query, results, agent_name)
        
    #     # Update conversation memory
    #     self.conversation_history.append(f"User: {query}")
    #     self.conversation_history.append(f"Bot: {response[:150]}")
    #     if len(self.conversation_history) > 8:
    #         self.conversation_history = self.conversation_history[-8:]
        
    #     return {
    #         'response': response,
    #         'context_used': [r['content'] for r in results[:3]],
    #         'confidence': results[0]['score']
    #     }
    

    # Update in rag_system_gpt2.py - modify the get_rag_response method

    def get_rag_response(self, query: str, agent_name: str = "Assistant", conversation_history: list = None) -> Dict[str, Any]:
        """Main RAG pipeline with conversation history"""
        
        if not self.is_ready():
            return {
                'response': f"Hi! I'm {agent_name}. My system is initializing, please wait a moment.",
                'context_used': [],
                'confidence': 0.0
            }
        
        # Build context from conversation history
        history_context = ""
        if conversation_history and len(conversation_history) > 1:
            # Use last 2 exchanges for context
            recent_history = conversation_history[-2:]
            for msg in recent_history:
                if msg["role"] == "user":
                    history_context += f"User: {msg['content']}\n"
                else:
                    history_context += f"Assistant: {msg['content']}\n"
        
        # Enhanced search with conversation context
        enhanced_query = query
        if conversation_history:
            # Add context from recent messages to improve search
            recent_user_msgs = [msg["content"] for msg in conversation_history[-3:] if msg["role"] == "user"]
            if len(recent_user_msgs) > 1:
                context_keywords = " ".join(recent_user_msgs[:-1])  # Previous user messages
                enhanced_query = f"{context_keywords} {query}"
        
        # Search with enhanced query
        results = self.search_knowledge(enhanced_query, top_k=6)
        
        if not results or results[0]['score'] < 0.1:
            # Fallback with conversation awareness
            return self._get_contextual_fallback(query, agent_name, conversation_history)
        
        # Generate response with history context
        response = self.generate_with_gpt2(query, results, agent_name, history_context)
        
        # Update conversation memory
        self.conversation_history.append(f"User: {query}")
        self.conversation_history.append(f"Bot: {response[:150]}")
        if len(self.conversation_history) > 8:
            self.conversation_history = self.conversation_history[-8:]
        
        return {
            'response': response,
            'context_used': [r['content'] for r in results[:3]],
            'confidence': results[0]['score']
        }

    # def _get_contextual_fallback(self, query: str, agent_name: str, conversation_history: list = None) -> Dict[str, Any]:
    #     """Improved fallback that considers conversation history"""
        
    #     query_lower = query.lower()
        
    #     # Check if this continues previous conversation
    #     if conversation_history and len(conversation_history) > 1:
    #         last_bot_msg = None
    #         for msg in reversed(conversation_history):
    #             if msg["role"] == "assistant":
    #                 last_bot_msg = msg["content"].lower()
    #                 break
            
    #         # Continue from previous topic
    #         if last_bot_msg and "ecommerce" in last_bot_msg and any(word in query_lower for word in ['yes', 'sure', 'okay', 'tell me', 'more']):
    #             response = f"Great! Let me tell you more about our **E-Commerce Development** services:\n\n"
    #             response += "We build complete online stores with:\n• Shopping cart & checkout systems\n• Payment gateway integration (Stripe, PayPal)\n• Inventory management\n• Order tracking\n• Customer accounts\n• Mobile-responsive design\n• SEO optimization\n\nWe've helped businesses increase online sales by 300%+. Would you like to discuss your specific e-commerce needs?"
    #             return {'response': response, 'context_used': [], 'confidence': 0.4}
        
    #     # Service-specific responses
    #     if any(phrase in query_lower for phrase in ['website', 'web development', 'create website']):
    #         response = f"**Website Development Services** 🚀\n\nWe create stunning, high-performance websites:\n\n• **Custom Website Design** - Unique designs that reflect your brand\n• **E-Commerce Development** - Online stores with secure payments\n• **WordPress/CMS Development** - Easy-to-manage content systems\n• **Web Applications** - Complex business applications\n• **Responsive Design** - Perfect on all devices\n\nWe've built 500+ websites with 95% client satisfaction. What type of website do you need?"
        
    #     elif any(phrase in query_lower for phrase in ['ecommerce', 'e-commerce', 'online store']):
    #         response = f"**E-Commerce Development** 💻\n\nWe specialize in building online stores that convert:\n\n• **Platform Development** - Shopify, WooCommerce, Magento, Custom\n• **Payment Integration** - Stripe, PayPal, Square, Bank transfers\n• **Inventory Management** - Real-time stock tracking\n• **Mobile Shopping** - Optimized for mobile users\n• **SEO & Marketing** - Built-in optimization features\n\nOur e-commerce clients typically see 200-500% sales growth. Tell me about your products!"
        
    #     elif any(phrase in query_lower for phrase in ['services', 'what you do', 'offerings']):
    #         response = f"**Our Technology Services** 🛠️\n\nAt TechCulture.ai, we offer:\n\n**🎯 Core Services:**\n• Website Design & Development\n• E-Commerce Development\n• Mobile App Development (iOS & Android)\n• Digital Marketing & SEO\n\n**💼 Business Solutions:**\n• CRM, LMS, ERP Systems\n• API Development & Integration\n• AI & Machine Learning\n• Cloud Solutions & Security\n\n**🏢 Industry Specialization:**\n• FinTech & Banking\n• Healthcare IT\n• Retail & E-commerce\n• Education Technology\n• 25+ other industries\n\nWhich area interests you most?"
        
    #     elif any(phrase in query_lower for phrase in ['mobile app', 'ios', 'android']):
    #         response = f"**Mobile App Development** 📱\n\nWe build native and cross-platform apps:\n\n• **iOS Development** - Swift, Objective-C\n• **Android Development** - Kotlin, Java\n• **Cross-Platform** - React Native, Flutter\n• **App Store Optimization** - Get more downloads\n• **Backend Integration** - APIs, databases, cloud services\n\nOur apps have been downloaded 1M+ times. What's your app idea?"
        
    #     else:
    #         response = f"Hi! I'm {agent_name} from TechCulture.ai. We're a full-service technology company with 50+ experts. We've delivered 1000+ projects for 500+ clients across 30+ industries.\n\n**What we excel at:**\n• Custom software development\n• Digital transformation\n• Scalable technology solutions\n• Ongoing support & maintenance\n\nWhat specific challenge can I help you solve today?"
        
    #     return {'response': response, 'context_used': [], 'confidence': 0.3}


    def _get_contextual_fallback(self, query: str, agent_name: str, conversation_history: list = None) -> Dict[str, Any]:
        """Improved fallback that considers conversation history and handles out-of-context questions"""
        
        query_lower = query.lower()
        
        # Detect out-of-context questions (products, purchases, etc.)
        out_of_context_keywords = [
            'buy', 'purchase', 'sell', 'shop', 'store', 'product', 'iphone', 
            'smartphone', 'laptop', 'computer', 'hardware', 'device', 'sell me',
            'how to buy', 'where to buy', 'price of', 'cost of'
        ]
        
        # Check if this is an out-of-context question about buying products
        if any(keyword in query_lower for keyword in out_of_context_keywords):
            response = f"I understand you're asking about purchasing products, but I specialize in technology services at TechCulture.ai. 🛠️\n\n"
            response += "We don't sell physical products like phones or devices. Instead, we provide:\n\n"
            response += "• **Custom Software Development** - Websites, apps, business systems\n• **Digital Solutions** - E-commerce platforms, mobile applications\n• **Technology Consulting** - IT strategy and digital transformation\n\n"
            response += "If you're looking to build a website, app, or digital solution for your business, I'd be happy to help! What type of technology project are you working on?"
            return {'response': response, 'context_used': [], 'confidence': 0.3}
        
        # Check if this continues previous conversation
        if conversation_history and len(conversation_history) > 1:
            last_bot_msg = None
            for msg in reversed(conversation_history):
                if msg["role"] == "assistant":
                    last_bot_msg = msg["content"].lower()
                    break
            
            # Continue from previous topic
            if last_bot_msg and "ecommerce" in last_bot_msg and any(word in query_lower for word in ['yes', 'sure', 'okay', 'tell me', 'more']):
                response = f"Great! Let me tell you more about our **E-Commerce Development** services:\n\n"
                response += "We build complete online stores with:\n• Shopping cart & checkout systems\n• Payment gateway integration (Stripe, PayPal)\n• Inventory management\n• Order tracking\n• Customer accounts\n• Mobile-responsive design\n• SEO optimization\n\nWe've helped businesses increase online sales by 300%+. Would you like to discuss your specific e-commerce needs?"
                return {'response': response, 'context_used': [], 'confidence': 0.4}
        
        # Service-specific responses
        if any(phrase in query_lower for phrase in ['website', 'web development', 'create website']):
            response = f"**Website Development Services** 🚀\n\nWe create stunning, high-performance websites:\n\n• **Custom Website Design** - Unique designs that reflect your brand\n• **E-Commerce Development** - Online stores with secure payments\n• **WordPress/CMS Development** - Easy-to-manage content systems\n• **Web Applications** - Complex business applications\n• **Responsive Design** - Perfect on all devices\n\nWe've built 500+ websites with 95% client satisfaction. What type of website do you need?"
        
        elif any(phrase in query_lower for phrase in ['ecommerce', 'e-commerce', 'online store']):
            response = f"**E-Commerce Development** 💻\n\nWe specialize in building online stores that convert:\n\n• **Platform Development** - Shopify, WooCommerce, Magento, Custom\n• **Payment Integration** - Stripe, PayPal, Square, Bank transfers\n• **Inventory Management** - Real-time stock tracking\n• **Mobile Shopping** - Optimized for mobile users\n• **SEO & Marketing** - Built-in optimization features\n\nOur e-commerce clients typically see 200-500% sales growth. Tell me about your products!"
        
        elif any(phrase in query_lower for phrase in ['services', 'what you do', 'offerings']):
            response = f"**Our Technology Services** 🛠️\n\nAt TechCulture.ai, we offer:\n\n**🎯 Core Services:**\n• Website Design & Development\n• E-Commerce Development\n• Mobile App Development (iOS & Android)\n• Digital Marketing & SEO\n\n**💼 Business Solutions:**\n• CRM, LMS, ERP Systems\n• API Development & Integration\n• AI & Machine Learning\n• Cloud Solutions & Security\n\n**🏢 Industry Specialization:**\n• FinTech & Banking\n• Healthcare IT\n• Retail & E-commerce\n• Education Technology\n• 25+ other industries\n\nWhich area interests you most?"
        
        elif any(phrase in query_lower for phrase in ['mobile app', 'ios', 'android']):
            response = f"**Mobile App Development** 📱\n\nWe build native and cross-platform apps:\n\n• **iOS Development** - Swift, Objective-C\n• **Android Development** - Kotlin, Java\n• **Cross-Platform** - React Native, Flutter\n• **App Store Optimization** - Get more downloads\n• **Backend Integration** - APIs, databases, cloud services\n\nOur apps have been downloaded 1M+ times. What's your app idea?"
        
        else:
            response = f"Hi! I'm {agent_name} from TechCulture.ai. We're a full-service technology company with 50+ experts. We've delivered 1000+ projects for 500+ clients across 30+ industries.\n\n**What we excel at:**\n• Custom software development\n• Digital transformation\n• Scalable technology solutions\n• Ongoing support & maintenance\n\nWhat specific challenge can I help you solve today?"
        
        return {'response': response, 'context_used': [], 'confidence': 0.3}


    def close(self):
        if self.client:
            self.client.close()


def parse_business_config_file(filepath: str = 'business_config.txt') -> dict:
    """Parse business_config.txt"""
    config = {
        'COMPANY_NAME': 'Your Technology Solutions Company',
        'TAGLINE': 'Web Development, App Development, Digital Marketing & SEO Experts',
        'SERVICES': [],
        'HANDOFF_TRIGGERS': [],
        'CONTACT_INFO': []
    }
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        current_section = None
        current_service = None
        
        for line in lines:
            line = line.strip()
            
            if not line:
                continue
            
            if line.startswith('COMPANY_NAME:'):
                config['COMPANY_NAME'] = line.split(':', 1)[1].strip()
            elif line.startswith('TAGLINE:'):
                config['TAGLINE'] = line.split(':', 1)[1].strip()
            elif line == 'SERVICES:':
                current_section = 'SERVICES'
            elif line == 'HANDOFF_TRIGGERS:':
                current_section = 'HANDOFF_TRIGGERS'
            elif line == 'CONTACT_INFO:':
                current_section = 'CONTACT_INFO'
            elif line.startswith('- '):
                if current_section == 'HANDOFF_TRIGGERS':
                    config['HANDOFF_TRIGGERS'].append(line[2:])
                elif current_section == 'CONTACT_INFO':
                    config['CONTACT_INFO'].append(line[2:])
            elif current_section == 'SERVICES' and not line.startswith(' '):
                service_name = line.replace(':', '').strip()
                if service_name and service_name[0].isdigit():
                    service_name = service_name.split('.', 1)[1].strip()
                
                if service_name:
                    current_service = {
                        'name': service_name,
                        'features': []
                    }
                    config['SERVICES'].append(current_service)
            elif line.startswith('   - ') and current_service:
                current_service['features'].append(line[5:])
        
        return config
        
    except Exception as e:
        print(f"❌ Parse error: {e}")
        return config

