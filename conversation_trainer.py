"""
Method 2: Save Good Conversations for Training
Allows bot to learn from rated conversations
"""

import json
import datetime
from typing import Dict, List
from pymongo import MongoClient
import os

class ConversationTrainer:
    def __init__(self, mongodb_uri: str, db_name: str):
        """Initialize conversation trainer"""
        self.client = MongoClient(mongodb_uri)
        self.db = self.client[db_name]
        self.training_collection = self.db['training_conversations']
        self.feedback_collection = self.db['conversation_feedback']
        
        print("✅ Conversation Trainer initialized")
    
    def save_conversation_exchange(
        self, 
        user_question: str, 
        bot_response: str, 
        rating: str,  # 'good', 'bad', 'excellent'
        agent_name: str,
        context_used: List[str] = None
    ) -> bool:
        """Save a conversation exchange with rating"""
        try:
            exchange = {
                'user_question': user_question,
                'bot_response': bot_response,
                'rating': rating,
                'agent_name': agent_name,
                'context_used': context_used or [],
                'timestamp': datetime.datetime.now().isoformat(),
                'trained': False  # Not yet used for training
            }
            
            self.training_collection.insert_one(exchange)
            print(f"✅ Saved {rating} conversation for training")
            return True
            
        except Exception as e:
            print(f"❌ Failed to save conversation: {e}")
            return False
    
    def get_training_data(self, min_rating: str = 'good') -> List[Dict]:
        """Get conversations for training"""
        rating_values = {'bad': 0, 'good': 1, 'excellent': 2}
        min_value = rating_values.get(min_rating, 1)
        
        good_ratings = [k for k, v in rating_values.items() if v >= min_value]
        
        conversations = list(self.training_collection.find(
            {'rating': {'$in': good_ratings}},
            {'_id': 0}
        ))
        
        return conversations
    
    def export_training_data(self, filepath: str = 'training_data.json'):
        """Export training data to file"""
        try:
            conversations = self.get_training_data('good')
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(conversations, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Exported {len(conversations)} conversations to {filepath}")
            return True
            
        except Exception as e:
            print(f"❌ Export failed: {e}")
            return False
    
    def add_to_knowledge_base(
        self, 
        knowledge_collection,
        embedder
    ):
        """Add good conversations to knowledge base"""
        try:
            excellent_conversations = list(self.training_collection.find(
                {'rating': 'excellent', 'trained': False}
            ))
            
            added = 0
            for conv in excellent_conversations:
                # Create knowledge chunk from conversation
                content = f"Q: {conv['user_question']} A: {conv['bot_response']}"
                
                # Create embedding
                embedding = embedder.encode(content).tolist()
                
                # Add to knowledge base
                doc = {
                    'content': content,
                    'type': 'trained_conversation',
                    'metadata': {
                        'source': 'user_feedback',
                        'rating': 'excellent',
                        'original_question': conv['user_question']
                    },
                    'embedding': embedding
                }
                
                knowledge_collection.insert_one(doc)
                
                # Mark as trained
                self.training_collection.update_one(
                    {'_id': conv['_id']},
                    {'$set': {'trained': True}}
                )
                
                added += 1
            
            print(f"✅ Added {added} excellent conversations to knowledge base")
            return added
            
        except Exception as e:
            print(f"❌ Failed to add to knowledge base: {e}")
            return 0
    
    def get_statistics(self) -> Dict:
        """Get training statistics"""
        total = self.training_collection.count_documents({})
        excellent = self.training_collection.count_documents({'rating': 'excellent'})
        good = self.training_collection.count_documents({'rating': 'good'})
        bad = self.training_collection.count_documents({'rating': 'bad'})
        trained = self.training_collection.count_documents({'trained': True})
        
        return {
            'total_conversations': total,
            'excellent': excellent,
            'good': good,
            'bad': bad,
            'trained': trained,
            'pending_training': excellent + good - trained
        }
    
    def close(self):
        """Close connection"""
        self.client.close()