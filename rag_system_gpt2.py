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
            
#             summary = """TechCulture.ai: Professional technology company, 50+ experts, 500+ clients, 1000+ projects since 2020.
# Services: Web Development, Mobile Apps, Digital Marketing, SEO.
# Style: Friendly, helpful, specific, consultative. Always provide detailed answers with benefits and examples."""
            
            return content
        except:
            return "TechCulture.ai offers web development, mobile apps, digital marketing, and SEO services."
    

    def load_gpt2_model(self):
        """Load Fine-tuned GPT-2 Model for conversational generation"""
        try:
            print("🤖 Loading Fine-tuned GPT-2 Model...")
            
            # Use the fine-tuned model
            model_path = "./finetuned_gpt2"
            
            model_files_exist = (os.path.exists(os.path.join(model_path, "pytorch_model.bin")) or 
                               os.path.exists(os.path.join(model_path, "model.safetensors")))
            config_exists = os.path.exists(os.path.join(model_path, "config.json"))
            
            if os.path.exists(model_path) and model_files_exist and config_exists:
                print(f"✅ Found fine-tuned model at {model_path}")
                self.tokenizer = GPT2Tokenizer.from_pretrained(model_path)
                self.model = GPT2LMHeadModel.from_pretrained(model_path)
                print("✅ Loaded fine-tuned GPT-2 model")
            else:
                # Fallback to pre-trained
                print("⚠️ Fine-tuned model not found, using base model")
                print(f"   Model path exists: {os.path.exists(model_path)}")
                print(f"   Model files exist: {model_files_exist}")
                print(f"   Config exists: {config_exists}")
                self.tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
                self.model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
                print("⚠️ Using pre-trained GPT-2 (fine-tuned model not found)")
            
            # Set padding token
            self.tokenizer.pad_token = self.tokenizer.eos_token
            self.model.config.pad_token_id = self.tokenizer.eos_token_id
            self.model.eval()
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
        """Create better knowledge chunks for GPT-2"""
        chunks = []
        
        # Conversational company overview
        chunks.append({
            'content': "TechCulture.ai is a technology company founded in 2020 with 50+ experts. We've completed 1000+ projects for 500+ clients with 95% satisfaction. Our mission is empowering businesses through innovative technology solutions.",
            'type': 'company_conversational',
            'metadata': {'priority': 'highest'}
        })
        
        # Service descriptions in conversational format
        service_descriptions = {
            'web_development': "We create beautiful, high-performance websites that drive business growth. Our web development services include custom design, e-commerce platforms, and web applications that turn visitors into customers.",
            'mobile_development': "We build native and cross-platform mobile apps that users love. From concept to App Store deployment, we handle everything including UI/UX design, development, testing, and launch.",
            'digital_marketing': "We create data-driven marketing strategies that deliver measurable results. Our team specializes in ROI-focused campaigns across social media, search engines, email, and content marketing.",
            'seo_services': "We help businesses get found on Google organically. Our comprehensive SEO strategies combine technical optimization, content creation, and link building for sustainable first-page rankings."
        }
        
        for service_key, description in service_descriptions.items():
            chunks.append({
                'content': description,
                'type': 'service_conversational',
                'metadata': {'service': service_key, 'priority': 'high'}
            })
        
        # Benefits and outcomes (what clients care about)
        benefits = [
            "Our websites typically increase client conversions by 30-50% through optimized design and performance.",
            "Mobile apps we've built have been downloaded over 1 million times with 4.7+ star ratings.",
            "SEO campaigns consistently achieve 200-500% traffic increases and first-page Google rankings.",
            "E-commerce platforms we develop often generate $500K+ in monthly revenue for our clients."
        ]
        
        for benefit in benefits:
            chunks.append({
                'content': benefit,
                'type': 'benefits',
                'metadata': {'priority': 'medium'}
            })
        
        # Process information
        chunks.append({
            'content': "We follow a proven 5-phase process: Discovery & Strategy, Design & Planning, Development & Testing, Deployment & Launch, and Support & Optimization. This ensures 95% client satisfaction and on-time delivery.",
            'type': 'process',
            'metadata': {'priority': 'medium'}
        })
        
        print(f"📦 Created {len(chunks)} conversational knowledge chunks")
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
        """Enhanced semantic search with query expansion"""
        if self.collection is None or not self.embedder:
            return []
        
        try:
            # Query expansion for better retrieval
            expanded_queries = self._expand_query(query)
            all_results = []
            
            for expanded_query in expanded_queries:
                query_embedding = self.embedder.encode(expanded_query).tolist()
                all_docs = list(self.collection.find({}, {'_id': 0}))
                
                if not all_docs:
                    continue
                
                for doc in all_docs:
                    score = self._cosine_similarity(query_embedding, doc['embedding'])
                    
                    # Enhanced priority boosting
                    priority = doc.get('metadata', {}).get('priority', 'normal')
                    if priority == 'highest':
                        score *= 1.3
                    elif priority == 'high':
                        score *= 1.15
                    
                    # Boost service-specific content
                    if 'service' in doc.get('type', ''):
                        score *= 1.1
                    
                    all_results.append({
                        'content': doc['content'],
                        'type': doc['type'],
                        'metadata': doc['metadata'],
                        'score': score,
                        'query': expanded_query
                    })
            
            # Deduplicate and sort
            unique_results = {}
            for result in all_results:
                content = result['content']
                if content not in unique_results or result['score'] > unique_results[content]['score']:
                    unique_results[content] = result
            
            sorted_results = sorted(unique_results.values(), key=lambda x: x['score'], reverse=True)
            
            print(f"🔍 '{query}' -> Top {len(sorted_results[:top_k])} results, best score: {sorted_results[0]['score']:.3f}")
            
            return sorted_results[:top_k]
        
        except Exception as e:
            print(f"❌ Search error: {e}")
            return []

    def _expand_query(self, query: str) -> List[str]:
        """Expand query with synonyms and related terms"""
        base_query = query.lower()
        expansions = [base_query]
        
        # Service-related expansions
        service_mappings = {
            'website': ['web development', 'web design', 'site', 'online presence'],
            'web development': ['website', 'web app', 'web application', 'online platform'],
            'mobile': ['mobile app', 'ios', 'android', 'phone application'],
            'app': ['application', 'mobile app', 'software', 'platform'],
            'design': ['custom design', 'ui/ux', 'user interface', 'look and feel'],
            'services': ['offerings', 'solutions', 'capabilities', 'what you do']
        }
        
        for term, synonyms in service_mappings.items():
            if term in base_query:
                for synonym in synonyms:
                    expanded = base_query.replace(term, synonym)
                    expansions.append(expanded)
        
        return expansions

    def _cosine_similarity(self, v1: List[float], v2: List[float]) -> float:
        a = np.array(v1)
        b = np.array(v2)
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-10))
    
    def generate_with_gpt2(self, query: str, context_items: List[Dict], agent_name: str, history_context: str = "") -> str:
        """Enhanced GPT-2 generation with better parameters"""
        if not self.model_loaded:
            return self._manual_response(query, context_items, agent_name)
        
        try:
            # Build context
            context_texts = [item['content'] for item in context_items[:4]]
            context_str = " ".join(context_texts)[:400]
            
            # Create more conversational prompt
            prompt = f"""TechCulture.ai Sales Conversation:

    Company: {self.company_context[:200]}

    Relevant Information: {context_str}

    {history_context}Customer: {query}
    {agent_name}:"""

            # Tokenize with proper settings
            inputs = self.tokenizer(
                prompt,
                return_tensors="pt",
                max_length=512,
                truncation=True,
                padding=True
            )
            
            if torch.cuda.is_available():
                inputs = {k: v.cuda() for k, v in inputs.items()}
            
            # Enhanced generation parameters for better creativity
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_length=len(inputs['input_ids'][0]) + 150,  # More tokens for better responses
                    min_length=len(inputs['input_ids'][0]) + 40,
                    temperature=0.85,  # Slightly higher for more variation
                    top_p=0.90,
                    top_k=40,
                    do_sample=True,
                    no_repeat_ngram_size=2,  # Less restrictive
                    repetition_penalty=1.1,   # Less penalty
                    pad_token_id=self.tokenizer.eos_token_id,
                    eos_token_id=self.tokenizer.eos_token_id,
                    num_return_sequences=1,
                    early_stopping=True
                )
            
            # Decode
            generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Extract assistant response more robustly
            if f"{agent_name}:" in generated_text:
                response = generated_text.split(f"{agent_name}:")[-1].strip()
            else:
                # If pattern not found, take everything after the prompt
                response = generated_text[len(prompt):].strip()
            
            # Better response cleaning
            response = response.split("Customer:")[0].split("User:")[0].strip()
            
            # Remove any trailing incomplete sentences
            if '.' in response:
                response = response.rsplit('.', 1)[0] + '.'
            
            # Validate response quality
            if self._is_valid_response(response, query):
                print(f"✅ GPT-2 generated: {response[:100]}...")
                return response
            else:
                print(f"⚠️ GPT-2 response failed validation, using fallback")
                return self._manual_response(query, context_items, agent_name)
            
        except Exception as e:
            print(f"❌ GPT-2 error: {e}")
            return self._manual_response(query, context_items, agent_name)

    def _is_valid_response(self, response: str, query: str) -> bool:
        """Validate if GPT-2 response is acceptable"""
        if len(response) < 15 or len(response) > 800:
            return False
        
        # Check if response is just repeating the question
        query_words = set(query.lower().split())
        response_words = set(response.lower().split())
        overlap = len(query_words.intersection(response_words)) / len(query_words) if query_words else 0
        
        if overlap > 0.7:  # Too much repetition
            return False
        
        # Check for reasonable sentence structure
        sentences = response.split('.')
        if len(sentences) > 0 and len(sentences[0].split()) < 3:
            return False
        
        return True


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



  
    def _update_conversation_memory(self, query: str, response: str):
        """Update conversation memory - MISSING METHOD ADDED"""
        self.conversation_history.append(f"User: {query}")
        self.conversation_history.append(f"Bot: {response[:150]}")
        if len(self.conversation_history) > 8:
            self.conversation_history = self.conversation_history[-8:]

    def _get_fallback_response(self, query: str, agent_name: str) -> Dict[str, Any]:
        """Get fallback response when system isn't ready"""
        return {
            'response': f"Hi! I'm {agent_name}. My system is initializing, please wait a moment.",
            'context_used': [],
            'confidence': 0.0
        }



    def get_rag_response(self, query: str, agent_name: str = "Assistant", conversation_history: list = None) -> Dict[str, Any]:
        """Enhanced RAG pipeline with quality monitoring"""
        
        if not self.is_ready():
            return self._get_fallback_response(query, agent_name)
        
        # Build context from conversation history
        history_context = self._build_history_context(conversation_history)
        
        # Enhanced search
        enhanced_query = self._enhance_query_with_context(query, conversation_history)
        results = self.search_knowledge(enhanced_query, top_k=6)
        
        # Quality threshold for search results
        if not results or results[0]['score'] < 0.08:
            print("🔍 Low search confidence, using contextual fallback")
            return self._get_contextual_fallback(query, agent_name, conversation_history)
        
        # Calculate confidence score
        confidence = results[0]['score']
        print(f"🔍 Search confidence: {confidence:.3f} ({confidence*100:.1f}%)")
        
        # Only use GPT-2 if confidence is above 60%
        if confidence >= 0.6:
            print("🤖 High confidence - attempting GPT-2 generation...")
            gpt_response = self.generate_with_gpt2(query, results, agent_name, history_context)
            
            # Validate GPT-2 response quality
            if gpt_response and not gpt_response.startswith("Hi! I'm") and len(gpt_response) > 40:
                print(f"✅ Using GPT-2 response (confidence: {confidence:.2f})")
                
                # Update conversation memory
                self._update_conversation_memory(query, gpt_response)
                
                return {
                    'response': gpt_response,
                    'context_used': [r['content'] for r in results[:3]],
                    'confidence': confidence,
                    'source': 'gpt2'
                }
            else:
                print("⚠️ GPT-2 response quality insufficient, using manual fallback")
        else:
            print(f"� Confidence below 60% ({confidence*100:.1f}%) - using manual response")
        
        # Use manual response for low confidence or failed GPT-2 generation
        return self._get_contextual_fallback(query, agent_name, conversation_history)

    def _build_history_context(self, conversation_history: list) -> str:
        """Build context from conversation history"""
        if not conversation_history or len(conversation_history) <= 1:
            return ""
        
        history_context = "Previous conversation:\n"
        recent_history = conversation_history[-4:]  # Last 2 exchanges
        
        for msg in recent_history:
            if msg["role"] == "user":
                history_context += f"Customer: {msg['content']}\n"
            else:
                history_context += f"Assistant: {msg['content']}\n"
        
        return history_context + "\n"

    def _enhance_query_with_context(self, query: str, conversation_history: list) -> str:
        """Enhance query with conversation context"""
        if not conversation_history:
            return query
        
        # Extract recent topics
        recent_topics = []
        for msg in conversation_history[-3:]:
            if msg["role"] == "user":
                recent_topics.append(msg['content'])
        
        if len(recent_topics) > 1:
            context = " ".join(recent_topics[:-1])
            return f"{context} {query}"
        
        return query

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

