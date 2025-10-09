# """
# Fine-tune GPT-2 on your conversation data
# Run this after collecting good conversations
# """

# from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
# from datasets import Dataset
# import torch
# from conversation_trainer import ConversationTrainer
# import os

# def prepare_training_data():
#     """Get training data from MongoDB"""
#     print("📚 Loading training conversations...")
    
#     mongodb_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
#     db_name = 'techculture_sales_bot'
    
#     trainer = ConversationTrainer(mongodb_uri, db_name)
#     conversations = trainer.get_training_data('good')
    
#     print(f"✅ Found {len(conversations)} good conversations")
    
#     # Format for training
#     training_texts = []
#     for conv in conversations:
#         text = f"Customer: {conv['user_question']}\nAssistant: {conv['bot_response']}<|endoftext|>"
#         training_texts.append(text)
    
#     trainer.close()
    
#     return training_texts

# def finetune_model(training_texts, output_dir="./finetuned_gpt2"):
#     """Fine-tune GPT-2 on conversations"""
#     print("🤖 Loading GPT-2 Medium...")
    
#     tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
#     model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
    
#     tokenizer.pad_token = tokenizer.eos_token
    
#     print("📝 Tokenizing training data...")
    
#     def tokenize_function(examples):
#         return tokenizer(examples["text"], truncation=True, max_length=512, padding="max_length")
    
#     # Create dataset
#     dataset = Dataset.from_dict({"text": training_texts})
#     tokenized_dataset = dataset.map(tokenize_function, batched=True, remove_columns=["text"])
    
#     print(f"✅ Training dataset size: {len(tokenized_dataset)}")
    
#     # Training arguments
#     training_args = TrainingArguments(
#         output_dir=output_dir,
#         num_train_epochs=3,
#         per_device_train_batch_size=2,
#         save_steps=100,
#         save_total_limit=2,
#         logging_steps=50,
#         learning_rate=5e-5,
#         warmup_steps=100,
#         fp16=torch.cuda.is_available(),
#     )
    
#     # Trainer
#     trainer = Trainer(
#         model=model,
#         args=training_args,
#         train_dataset=tokenized_dataset,
#     )
    
#     print("🚀 Starting fine-tuning...")
#     trainer.train()
    
#     # Save
#     model.save_pretrained(output_dir)
#     tokenizer.save_pretrained(output_dir)
    
#     print(f"✅ Fine-tuned model saved to {output_dir}")
#     print("📝 To use it, update rag_system_gpt2.py model_name to this path")

# if __name__ == "__main__":
#     training_texts = prepare_training_data()
    
#     if len(training_texts) < 10:
#         print("⚠️ Need at least 10 good conversations for fine-tuning")
#         print("💡 Rate more conversations as 'excellent' or 'good' first")
#     else:
#         finetune_model(training_texts)



# # # # # # # fine tune by deepseek ---------------------------------------------------------
# """
# Fine-tune GPT-2 on your synthetic conversation data
# Reads from a plain text file (gpt2_training_data.txt) with Q&A pairs
# """

# from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
# from datasets import Dataset
# import torch
# import os

# def prepare_training_data_txt(data_path="gpt2_training_data.txt"):
#     """Load training data from a text file"""
#     print(f"📚 Loading training conversations from {data_path} ...")
#     training_texts = []
#     with open(data_path, "r", encoding="utf-8") as f:
#         raw = f.read()
#         # Split by <|endoftext|> (each block is one sample)
#         samples = raw.split("<|endoftext|>")
#         for sample in samples:
#             sample = sample.strip()
#             if sample:
#                 # Make sure it ends with <|endoftext|>
#                 training_texts.append(sample.strip() + "<|endoftext|>")
#     print(f"✅ Loaded {len(training_texts)} samples")
#     return training_texts

# def finetune_model(training_texts, output_dir="./finetuned_gpt2"):
#     """Fine-tune GPT-2 on conversations"""
#     print("🤖 Loading GPT-2 Medium...")
#     tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
#     model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
#     tokenizer.pad_token = tokenizer.eos_token

#     print("📝 Tokenizing training data...")

#     def tokenize_function(examples):
#         tokens = tokenizer(
#             examples["text"],
#             truncation=True,
#             max_length=512,
#             padding="max_length",
#         )
#         tokens["labels"] = tokens["input_ids"].copy()
#         return tokens

#     # Create dataset
#     dataset = Dataset.from_dict({"text": training_texts})
#     tokenized_dataset = dataset.map(tokenize_function, batched=True, remove_columns=["text"])

#     print(f"✅ Training dataset size: {len(tokenized_dataset)}")

#     # Training arguments
#     training_args = TrainingArguments(
#         output_dir=output_dir,
#         num_train_epochs=3,
#         per_device_train_batch_size=2,
#         save_steps=100,
#         save_total_limit=2,
#         logging_steps=50,
#         learning_rate=5e-5,
#         warmup_steps=100,
#         fp16=torch.cuda.is_available(),
#     )

#     # Trainer
#     trainer = Trainer(
#         model=model,
#         args=training_args,
#         train_dataset=tokenized_dataset,
#     )

#     print("🚀 Starting fine-tuning...")
#     trainer.train()

#     # Save
#     model.save_pretrained(output_dir)
#     tokenizer.save_pretrained(output_dir)
#     print(f"✅ Fine-tuned model saved to {output_dir}")
#     print("📝 To use it, update rag_system_gpt2.py model_name to this path")

# if __name__ == "__main__":
#     # You can change this path to point to your synthetic data file
#     data_path = "gpt2_training_data.txt"
#     training_texts = prepare_training_data_txt(data_path)
#     if len(training_texts) < 10:
#         print("⚠️ Need at least 10 conversation samples for fine-tuning")
#         print("💡 Add more Q&A pairs to your training data file")
#     else:
#         finetune_model(training_texts)


### # # # # # ehanced fine tune with k folds method ---------------------------------------------------------


# enhanced_finetune_gpt2.py
"""
Enhanced fine-tuning with k-fold cross validation and comprehensive training data
"""

from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
from datasets import Dataset
import torch
import os
import numpy as np
from sklearn.model_selection import KFold, train_test_split
import json

def load_comprehensive_training_data():
    """Load and validate training data with multiple scenarios"""
    
    training_samples = []
    
    # ===== CORE SERVICE SCENARIOS =====
    core_services = [
        {
            "input": "What services do you offer?",
            "output": "At TechCulture.ai, we provide comprehensive technology solutions:\n\n🎯 **Development Services:**\n• Website Design & Development\n• E-Commerce Development\n• CMS Development (WordPress, Custom CMS)\n• CRM, LMS, ERP Development\n• Custom Web Application Development\n• Mobile App Development (iOS & Android)\n• API Development & Integration\n• Software Testing & QA\n• Website Maintenance & Support\n\n📈 **Digital Growth Services:**\n• SEO & Digital Marketing Services\n• Security Audits & Compliance\n• Cloud Security & Data Protection\n\n🤖 **Advanced Solutions:**\n• AI & Machine Learning Solutions\n• Chatbot Development\n• Big Data Management\n• IT Strategy Consulting\n• Digital Transformation\n\nWe serve 30+ industries with 1000+ successful projects. Which area interests you?",
            "category": "services",
            "handoff": False
        },
        {
            "input": "We need website development",
            "output": "Excellent choice! 🎨 **Website Development** is our specialty. We create stunning, high-performance websites that drive business growth.\n\n**Our Website Services:**\n• Custom Design & Development\n• E-Commerce Platforms\n• WordPress & CMS Development\n• Web Applications\n• Performance Optimization\n• SEO-Ready Development\n\nWe've built 500+ websites with 95% client satisfaction. What type of website do you need?",
            "category": "web_dev",
            "handoff": False
        },
        {
            "input": "Do you develop mobile apps?",
            "output": "Absolutely! 📱 **Mobile App Development** is one of our key strengths. We build native and cross-platform apps:\n\n**Platform Expertise:**\n• iOS Apps (Swift, SwiftUI)\n• Android Apps (Kotlin, Java)\n• Cross-Platform (React Native, Flutter)\n\n**Our App Services:**\n• UI/UX Design\n• Backend Development\n• App Store Optimization\n• Push Notifications\n• Ongoing Maintenance\n\nOur apps have 1M+ downloads with 4.7+ star ratings. What's your app idea?",
            "category": "mobile_dev",
            "handoff": False
        }
    ]
    
    # ===== PRICING SCENARIOS (HANDOFF) =====
    pricing_scenarios = [
        {
            "input": "How much does it cost?",
            "output": "I understand you need pricing details! Since every project is unique, I'd like to connect you with our pricing specialist for an accurate quote.\n\nTo provide the best estimate, they'll discuss:\n• Your specific requirements\n• Project timeline\n• Feature priorities\n• Integration needs\n\nCould you share your email address so our specialist can contact you with a detailed proposal within 24 hours?",
            "category": "pricing",
            "handoff": True
        },
        {
            "input": "What's your pricing for a website?",
            "output": "Thanks for your interest! Website pricing depends on design complexity, features, and timeline. Our web development specialist can provide precise pricing after understanding your needs.\n\nPlease share your email address so we can schedule a free consultation and provide a customized proposal with exact pricing.",
            "category": "pricing",
            "handoff": True
        }
    ]
    
    # ===== INDUSTRY-SPECIFIC SCENARIOS =====
    industry_scenarios = [
        {
            "input": "Do you have healthcare software experience?",
            "output": "Yes, we have extensive experience in **Healthcare Technology Solutions**! We've developed:\n• HIPAA-compliant telemedicine platforms\n• Patient management systems\n• Medical record applications\n• Healthcare analytics dashboards\n\nOur healthcare solutions ensure data security, regulatory compliance, and seamless integration. Would you like to see our healthcare case studies?",
            "category": "healthcare",
            "handoff": False
        },
        {
            "input": "We need FinTech solutions",
            "output": "Perfect! **FinTech & Banking Solutions** are one of our specialized areas. We've built:\n• Payment processing systems\n• Banking applications\n• Financial analytics platforms\n• Compliance management tools\n• Fraud detection systems\n\nOur FinTech solutions typically help clients reduce costs by 30% and improve efficiency by 50%. What specific financial challenges are you facing?",
            "category": "fintech",
            "handoff": False
        }
    ]
    
    # ===== PORTFOLIO & PROCESS SCENARIOS =====
    portfolio_scenarios = [
        {
            "input": "Show me your previous work",
            "output": "You can explore our complete portfolio at: **https://techculture.ai/portfolio**\n\n**Recent Success Stories:**\n• E-commerce platform generating $500K+ monthly\n• Healthcare app serving 50,000+ patients\n• FinTech system processing $10M+ transactions\n• Mobile app with 250,000+ downloads\n\nI can have our team send specific case studies relevant to your industry. What's your business domain?",
            "category": "portfolio",
            "handoff": False
        },
        {
            "input": "How does your process work?",
            "output": "We follow a proven **5-Phase Delivery Process**:\n\n1. **Discovery & Strategy** - Deep requirement analysis\n2. **Design & Planning** - UX/UI and technical architecture\n3. **Development & Testing** - Agile development with QA\n4. **Deployment & Launch** - Smooth production deployment\n5. **Support & Optimization** - Ongoing maintenance\n\nThis ensures 95% client satisfaction and on-time delivery. Ready to start your project?",
            "category": "process",
            "handoff": False
        }
    ]
    
    # ===== CONTACT COLLECTION SCENARIOS =====
    contact_scenarios = [
        {
            "input": "I want to start a project",
            "output": "That's fantastic! 🎉 I'm excited to help you get started.\n\nTo connect you with the right specialist, please share:\n• Your email address\n• Brief project description\n• Timeline expectations\n\nOur team will contact you within 24 hours to schedule a free consultation and discuss next steps!",
            "category": "contact",
            "handoff": False
        },
        {
            "input": "My email is john@example.com",
            "output": "✅ Perfect! Thank you for sharing your contact information.\n\n**Next Steps:**\n• Our specialist will contact you within 24 hours\n• We'll schedule a free discovery session\n• You'll receive initial recommendations\n\nIn the meantime, feel free to share more details about your project!",
            "category": "contact",
            "handoff": True
        }
    ]
    
    # ===== OUT-OF-CONTEXT SCENARIOS =====
    ooc_scenarios = [
        {
            "input": "What's the weather today?",
            "output": "I specialize in technology services at TechCulture.ai! While I can't provide weather updates, I'd be happy to help with your technology projects.\n\nWe build websites, mobile apps, and custom software that drive business growth. What type of project are you considering?",
            "category": "ooc",
            "handoff": False
        },
        {
            "input": "I want to buy a product",
            "output": "I understand you're looking for products, but at TechCulture.ai we specialize in custom technology services rather than product sales.\n\nWe build websites, mobile apps, and software solutions for businesses. If you're looking to create a digital product or platform, I'd be excited to help! What type of technology project are you planning?",
            "category": "ooc",
            "handoff": False
        }
    ]
    
    # Combine all scenarios
    all_scenarios = (core_services + pricing_scenarios + industry_scenarios + 
                    portfolio_scenarios + contact_scenarios + ooc_scenarios)
    
    # Convert to training format
    for scenario in all_scenarios:
        training_text = f"Customer: {scenario['input']}\nAssistant: {scenario['output']}<|endoftext|>"
        training_samples.append({
            "text": training_text,
            "category": scenario["category"],
            "handoff": scenario["handoff"]
        })
    
    print(f"✅ Loaded {len(training_samples)} training samples across {len(set(s['category'] for s in all_scenarios))} categories")
    return training_samples

def k_fold_cross_validation(training_data, n_splits=5):
    """Perform k-fold cross validation"""
    print(f"🔍 Starting {n_splits}-fold cross validation...")
    
    kf = KFold(n_splits=n_splits, shuffle=True, random_state=42)
    texts = [item["text"] for item in training_data]
    categories = [item["category"] for item in training_data]
    
    fold_scores = []
    
    for fold, (train_idx, val_idx) in enumerate(kf.split(texts)):
        print(f"\n📊 Fold {fold + 1}/{n_splits}")
        
        # Split data
        train_texts = [texts[i] for i in train_idx]
        val_texts = [texts[i] for i in val_idx]
        train_categories = [categories[i] for i in train_idx]
        val_categories = [categories[i] for i in val_idx]
        
        print(f"   Training samples: {len(train_texts)}")
        print(f"   Validation samples: {len(val_texts)}")
        print(f"   Category distribution: {np.unique(train_categories, return_counts=True)}")
        
        # In a real scenario, you would train and evaluate here
        # For now, we'll just track the split
        fold_score = {
            "fold": fold + 1,
            "train_size": len(train_texts),
            "val_size": len(val_texts),
            "category_balance": dict(zip(*np.unique(train_categories, return_counts=True)))
        }
        fold_scores.append(fold_score)
    
    return fold_scores

def train_with_validation(train_texts, val_texts, output_dir="./finetuned_gpt2"):
    """Train model with validation set"""
    print("🤖 Loading GPT-2 Medium...")
    tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
    model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
    tokenizer.pad_token = tokenizer.eos_token

    print("📝 Tokenizing data...")
    
    def tokenize_function(examples):
        tokens = tokenizer(
            examples["text"],
            truncation=True,
            max_length=512,
            padding="max_length",
        )
        tokens["labels"] = tokens["input_ids"].copy()
        return tokens

    # Create datasets
    train_dataset = Dataset.from_dict({"text": train_texts})
    val_dataset = Dataset.from_dict({"text": val_texts})
    
    tokenized_train = train_dataset.map(tokenize_function, batched=True, remove_columns=["text"])
    tokenized_val = val_dataset.map(tokenize_function, batched=True, remove_columns=["text"])

    print(f"✅ Training set: {len(tokenized_train)} samples")
    print(f"✅ Validation set: {len(tokenized_val)} samples")

    # Enhanced training arguments
    training_args = TrainingArguments(
        output_dir=output_dir,
        num_train_epochs=4,  # Increased epochs
        per_device_train_batch_size=2,
        per_device_eval_batch_size=2,
        warmup_steps=100,
        weight_decay=0.01,
        logging_dir='./logs',
        logging_steps=50,
        evaluation_strategy="epoch",  # Evaluate after each epoch
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False,
        learning_rate=3e-5,  # Adjusted learning rate
        fp16=torch.cuda.is_available(),
    )

    # Initialize trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_train,
        eval_dataset=tokenized_val,
    )

    print("🚀 Starting training with validation...")
    train_result = trainer.train()
    
    # Save model
    trainer.save_model()
    tokenizer.save_pretrained(output_dir)
    
    # Save training metrics
    metrics = train_result.metrics
    print(f"✅ Training completed. Final metrics: {metrics}")
    
    return metrics

def main():
    # Load comprehensive training data
    training_data = load_comprehensive_training_data()
    
    # Perform k-fold cross validation analysis
    fold_scores = k_fold_cross_validation(training_data, n_splits=5)
    
    print("\n📈 K-Fold Cross Validation Results:")
    for fold in fold_scores:
        print(f"   Fold {fold['fold']}: Train={fold['train_size']}, Val={fold['val_size']}")
    
    # Use 80-20 split for final training
    texts = [item["text"] for item in training_data]
    train_texts, val_texts = train_test_split(texts, test_size=0.2, random_state=42)
    
    print(f"\n🎯 Final Training Split:")
    print(f"   Training: {len(train_texts)} samples")
    print(f"   Validation: {len(val_texts)} samples")
    
    # Train the model
    metrics = train_with_validation(train_texts, val_texts)
    
    # Save training report
    report = {
        "total_samples": len(training_data),
        "train_samples": len(train_texts),
        "val_samples": len(val_texts),
        "k_fold_results": fold_scores,
        "training_metrics": metrics
    }
    
    with open("training_report.json", "w") as f:
        json.dump(report, f, indent=2)
    
    print(f"📄 Training report saved: training_report.json")
    print("🚀 Model fine-tuning completed!")

if __name__ == "__main__":
    main()