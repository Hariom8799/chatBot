# conversation_trainer.py
"""
Conversation Trainer for TechCulture.ai Sales Bot
Handles feedback collection, training data generation, and model improvement
"""

import json
import os
import datetime
from typing import Dict, List, Any, Optional
from pymongo import MongoClient
from pymongo.collection import Collection
import uuid
import random

class ConversationTrainer:
    def __init__(self, mongodb_uri: str, database_name: str):
        """Initialize conversation trainer with MongoDB connection"""
        self.client = None
        self.db = None
        self.conversations_collection = None
        self.feedback_collection = None
        self.training_data_collection = None
        
        try:
            self.client = MongoClient(mongodb_uri, serverSelectionTimeoutMS=5000)
            self.client.server_info()  # Test connection
            self.db = self.client[database_name]
            self.conversations_collection = self.db['conversations']
            self.feedback_collection = self.db['feedback']
            self.training_data_collection = self.db['training_data']
            print("✅ Conversation Trainer connected to MongoDB")
        except Exception as e:
            print(f"❌ MongoDB connection failed: {e}")
            # Fallback to file-based storage
            self._setup_file_storage()
    
    def _setup_file_storage(self):
        """Setup file-based storage as fallback"""
        self.storage_dir = "./conversation_data"
        os.makedirs(self.storage_dir, exist_ok=True)
        print("📁 Using file-based storage for conversation data")
    
    def save_conversation_exchange(self, 
                                 user_input: str, 
                                 bot_response: str, 
                                 rating: str,
                                 agent_name: str,
                                 context_used: List[str] = None,
                                 handoff_triggered: bool = False) -> bool:
        """Save a conversation exchange with feedback"""
        
        conversation_data = {
            "id": str(uuid.uuid4()),
            "timestamp": datetime.datetime.now().isoformat(),
            "user_input": user_input,
            "bot_response": bot_response,
            "rating": rating,  # "excellent", "good", "bad"
            "agent_name": agent_name,
            "context_used": context_used or [],
            "handoff_triggered": handoff_triggered,
            "improvement_suggested": False
        }
        
        try:
            if self.feedback_collection:
                self.feedback_collection.insert_one(conversation_data)
            else:
                # File-based storage
                filename = f"{self.storage_dir}/feedback_{datetime.datetime.now().strftime('%Y%m%d')}.json"
                self._append_to_file(filename, conversation_data)
            
            print(f"💾 Saved conversation feedback: {rating}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to save conversation: {e}")
            return False
    
    def save_full_conversation(self, conversation_history: List[Dict], session_id: str, final_rating: str = None):
        """Save complete conversation session"""
        
        conversation_data = {
            "session_id": session_id,
            "timestamp": datetime.datetime.now().isoformat(),
            "conversation": conversation_history,
            "message_count": len(conversation_history),
            "final_rating": final_rating,
            "handoff_count": sum(1 for msg in conversation_history if msg.get('handoff', False))
        }
        
        try:
            if self.conversations_collection:
                self.conversations_collection.insert_one(conversation_data)
            else:
                filename = f"{self.storage_dir}/conversations_{datetime.datetime.now().strftime('%Y%m%d')}.json"
                self._append_to_file(filename, conversation_data)
            
            print(f"💾 Saved full conversation: {session_id}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to save full conversation: {e}")
            return False
    
    def get_feedback_statistics(self) -> Dict[str, Any]:
        """Get statistics about conversation feedback"""
        
        try:
            if self.feedback_collection:
                total = self.feedback_collection.count_documents({})
                excellent = self.feedback_collection.count_documents({"rating": "excellent"})
                good = self.feedback_collection.count_documents({"rating": "good"})
                bad = self.feedback_collection.count_documents({"rating": "bad"})
                
                # Calculate average rating score
                rating_scores = {"excellent": 3, "good": 2, "bad": 1}
                total_score = (excellent * 3 + good * 2 + bad * 1)
                average_rating = total_score / total if total > 0 else 0
                
            else:
                # File-based statistics
                feedback_files = [f for f in os.listdir(self.storage_dir) if f.startswith('feedback_')]
                all_feedback = []
                
                for file in feedback_files:
                    file_path = os.path.join(self.storage_dir, file)
                    with open(file_path, 'r', encoding='utf-8') as f:
                        for line in f:
                            if line.strip():
                                all_feedback.append(json.loads(line))
                
                total = len(all_feedback)
                excellent = sum(1 for f in all_feedback if f.get('rating') == 'excellent')
                good = sum(1 for f in all_feedback if f.get('rating') == 'good')
                bad = sum(1 for f in all_feedback if f.get('rating') == 'bad')
                
                rating_scores = {"excellent": 3, "good": 2, "bad": 1}
                total_score = (excellent * 3 + good * 2 + bad * 1)
                average_rating = total_score / total if total > 0 else 0
            
            return {
                "total_conversations": total,
                "excellent": excellent,
                "good": good,
                "bad": bad,
                "average_rating": round(average_rating, 2),
                "success_rate": round((excellent + good) / total * 100, 2) if total > 0 else 0
            }
            
        except Exception as e:
            print(f"❌ Error getting statistics: {e}")
            return {
                "total_conversations": 0,
                "excellent": 0,
                "good": 0,
                "bad": 0,
                "average_rating": 0,
                "success_rate": 0
            }
    
    def get_training_data_from_feedback(self, min_rating: str = "good") -> List[Dict]:
        """Generate training data from excellent/good conversations"""
        
        training_samples = []
        
        try:
            if self.feedback_collection:
                # Get high-rated conversations from MongoDB
                query = {"rating": {"$in": ["excellent", "good"]}} if min_rating == "good" else {"rating": "excellent"}
                good_conversations = list(self.feedback_collection.find(query))
            else:
                # Get from file storage
                feedback_files = [f for f in os.listdir(self.storage_dir) if f.startswith('feedback_')]
                good_conversations = []
                
                for file in feedback_files:
                    file_path = os.path.join(self.storage_dir, file)
                    with open(file_path, 'r', encoding='utf-8') as f:
                        for line in f:
                            if line.strip():
                                conv = json.loads(line)
                                if conv.get('rating') in (["excellent", "good"] if min_rating == "good" else ["excellent"]):
                                    good_conversations.append(conv)
            
            # Convert to training format
            for conv in good_conversations:
                training_sample = {
                    "input": conv.get('user_input', ''),
                    "output": conv.get('bot_response', ''),
                    "category": self._classify_conversation(conv.get('user_input', '')),
                    "rating": conv.get('rating', 'good'),
                    "source": "feedback",
                    "timestamp": conv.get('timestamp', '')
                }
                training_samples.append(training_sample)
            
            print(f"📚 Generated {len(training_samples)} training samples from feedback")
            return training_samples
            
        except Exception as e:
            print(f"❌ Error generating training data: {e}")
            return []
    
    def _classify_conversation(self, user_input: str) -> str:
        """Classify conversation type for categorization"""
        input_lower = user_input.lower()
        
        if any(word in input_lower for word in ['price', 'cost', 'how much', 'quote']):
            return "pricing"
        elif any(word in input_lower for word in ['service', 'offer', 'do you', 'what do you']):
            return "services"
        elif any(word in input_lower for word in ['website', 'web', 'site']):
            return "web_development"
        elif any(word in input_lower for word in ['mobile', 'app', 'ios', 'android']):
            return "mobile_development"
        elif any(word in input_lower for word in ['seo', 'marketing', 'digital']):
            return "digital_marketing"
        elif any(word in input_lower for word in ['healthcare', 'fintech', 'ecommerce', 'education']):
            return "industry_specific"
        elif any(word in input_lower for word in ['portfolio', 'work', 'projects', 'case studies']):
            return "portfolio"
        elif any(word in input_lower for word in ['process', 'methodology', 'how do you', 'workflow']):
            return "process"
        else:
            return "general"
    
    def generate_augmented_training_data(self, base_samples: List[Dict], augmentation_factor: int = 3) -> List[Dict]:
        """Generate augmented training data by creating variations"""
        
        augmented_samples = []
        
        for sample in base_samples:
            # Add original sample
            augmented_samples.append(sample)
            
            # Create variations
            for i in range(augmentation_factor):
                variation = self._create_variation(sample)
                if variation:
                    augmented_samples.append(variation)
        
        print(f"🔄 Augmented {len(base_samples)} samples to {len(augmented_samples)} total samples")
        return augmented_samples
    
    def _create_variation(self, sample: Dict) -> Optional[Dict]:
        """Create a variation of a training sample"""
        try:
            input_text = sample['input']
            output_text = sample['output']
            category = sample['category']
            
            # Simple word substitutions for variation
            substitutions = {
                'website': ['web development', 'web design', 'online presence'],
                'app': ['mobile application', 'mobile app', 'application'],
                'service': ['offering', 'solution', 'capability'],
                'cost': ['price', 'pricing', 'budget'],
                'develop': ['build', 'create', 'make'],
                'need': ['want', 'require', 'looking for'],
                'how much': ['what is the cost', 'what does it cost', 'pricing for'],
                'what services': ['what do you offer', 'what can you do', 'your offerings']
            }
            
            varied_input = input_text
            varied_output = output_text
            
            # Apply some random substitutions
            for original, replacements in substitutions.items():
                if original in varied_input.lower() and random.random() > 0.7:
                    replacement = random.choice(replacements)
                    varied_input = varied_input.lower().replace(original, replacement)
                    varied_output = varied_output.lower().replace(original, replacement)
            
            # Capitalize first letter
            varied_input = varied_input[0].upper() + varied_input[1:] if varied_input else ""
            varied_output = varied_output[0].upper() + varied_output[1:] if varied_output else ""
            
            return {
                "input": varied_input,
                "output": varied_output,
                "category": category,
                "rating": sample.get('rating', 'good'),
                "source": "augmented",
                "original_id": sample.get('id')
            }
            
        except Exception as e:
            print(f"❌ Error creating variation: {e}")
            return None
    
    def export_training_data(self, output_file: str = "feedback_training_data.txt", include_augmented: bool = True):
        """Export training data in GPT-2 format"""
        
        try:
            # Get high-quality training data from feedback
            base_samples = self.get_training_data_from_feedback(min_rating="good")
            
            if include_augmented:
                training_samples = self.generate_augmented_training_data(base_samples)
            else:
                training_samples = base_samples
            
            # Convert to GPT-2 format
            gpt2_samples = []
            for sample in training_samples:
                gpt2_text = f"Customer: {sample['input']}\nAssistant: {sample['output']}<|endoftext|>"
                gpt2_samples.append(gpt2_text)
            
            # Save to file
            with open(output_file, 'w', encoding='utf-8') as f:
                for sample in gpt2_samples:
                    f.write(sample + '\n')
            
            print(f"💾 Exported {len(gpt2_samples)} training samples to {output_file}")
            
            # Also save metadata
            metadata = {
                "export_timestamp": datetime.datetime.now().isoformat(),
                "total_samples": len(gpt2_samples),
                "base_samples": len(base_samples),
                "augmented_samples": len(training_samples) - len(base_samples) if include_augmented else 0,
                "categories": {},
                "sources": {}
            }
            
            # Count by category and source
            for sample in training_samples:
                cat = sample['category']
                src = sample['source']
                metadata['categories'][cat] = metadata['categories'].get(cat, 0) + 1
                metadata['sources'][src] = metadata['sources'].get(src, 0) + 1
            
            with open(output_file.replace('.txt', '_metadata.json'), 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2)
            
            return len(gpt2_samples)
            
        except Exception as e:
            print(f"❌ Error exporting training data: {e}")
            return 0
    
    def analyze_problematic_responses(self) -> List[Dict]:
        """Analyze bad responses to identify patterns and improvements"""
        
        problematic_responses = []
        
        try:
            if self.feedback_collection:
                bad_conversations = list(self.feedback_collection.find({"rating": "bad"}))
            else:
                # Get from file storage
                feedback_files = [f for f in os.listdir(self.storage_dir) if f.startswith('feedback_')]
                bad_conversations = []
                
                for file in feedback_files:
                    file_path = os.path.join(self.storage_dir, file)
                    with open(file_path, 'r', encoding='utf-8') as f:
                        for line in f:
                            if line.strip():
                                conv = json.loads(line)
                                if conv.get('rating') == 'bad':
                                    bad_conversations.append(conv)
            
            for conv in bad_conversations:
                analysis = {
                    "user_input": conv.get('user_input', ''),
                    "bot_response": conv.get('bot_response', ''),
                    "issue_type": self._identify_issue_type(conv.get('user_input', ''), conv.get('bot_response', '')),
                    "suggested_improvement": self._suggest_improvement(conv.get('user_input', ''), conv.get('bot_response', '')),
                    "timestamp": conv.get('timestamp', '')
                }
                problematic_responses.append(analysis)
            
            print(f"🔍 Analyzed {len(problematic_responses)} problematic responses")
            return problematic_responses
            
        except Exception as e:
            print(f"❌ Error analyzing problematic responses: {e}")
            return []
    
    def _identify_issue_type(self, user_input: str, bot_response: str) -> str:
        """Identify the type of issue in a problematic response"""
        
        input_lower = user_input.lower()
        response_lower = bot_response.lower()
        
        if len(bot_response.strip()) < 20:
            return "too_short"
        elif "i don't know" in response_lower or "i cannot" in response_lower:
            return "unhelpful"
        elif "techculture" not in response_lower and "we" not in response_lower:
            return "missing_company_context"
        elif any(word in input_lower for word in ['price', 'cost']) and 'specialist' not in response_lower:
            return "pricing_handoff_missing"
        elif any(word in input_lower for word in ['buy', 'purchase', 'product']) and 'technology services' not in response_lower:
            return "out_of_context_handling"
        elif len(bot_response) > 500:
            return "too_long"
        else:
            return "general_quality"
    
    def _suggest_improvement(self, user_input: str, bot_response: str) -> str:
        """Suggest improvement for a problematic response"""
        
        issue_type = self._identify_issue_type(user_input, bot_response)
        
        suggestions = {
            "too_short": "Provide more detailed information about services and benefits",
            "unhelpful": "Always offer to connect with a specialist instead of saying no",
            "missing_company_context": "Include company name and value proposition",
            "pricing_handoff_missing": "Always hand off pricing questions to specialists",
            "out_of_context_handling": "Redirect to technology services and offer assistance",
            "too_long": "Keep responses concise but informative (3-5 sentences)",
            "general_quality": "Focus on benefits and client success stories"
        }
        
        return suggestions.get(issue_type, "Review and improve response quality")
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get comprehensive statistics (alias for get_feedback_statistics)"""
        return self.get_feedback_statistics()
    
    def _append_to_file(self, filename: str, data: Dict):
        """Append data to JSON file (one JSON object per line)"""
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False) + '\n')
    
    def close(self):
        """Close database connections"""
        if self.client:
            self.client.close()
            print("✅ Conversation Trainer connections closed")


# Example usage and testing
def main():
    """Test the Conversation Trainer"""
    
    # Initialize with test MongoDB URI (will fallback to file storage)
    trainer = ConversationTrainer("mongodb://localhost:27017", "techculture_bot")
    
    # Test saving conversation feedback
    trainer.save_conversation_exchange(
        user_input="What services do you offer?",
        bot_response="We offer web development, mobile apps, and digital marketing services...",
        rating="excellent",
        agent_name="Alex",
        context_used=["services_list", "company_info"]
    )
    
    # Test getting statistics
    stats = trainer.get_statistics()
    print(f"📊 Statistics: {stats}")
    
    # Test exporting training data
    sample_count = trainer.export_training_data()
    print(f"📁 Exported {sample_count} training samples")
    
    # Test analyzing problematic responses
    problems = trainer.analyze_problematic_responses()
    print(f"🔍 Found {len(problems)} problematic responses")
    
    trainer.close()

if __name__ == "__main__":
    main()