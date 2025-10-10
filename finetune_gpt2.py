# # finetune_gpt2.py
# """
# Enhanced fine-tuning with k-fold validation and massive training data
# """

# import os
# import json
# import numpy as np
# from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
# from datasets import Dataset
# import torch
# from sklearn.model_selection import KFold, train_test_split
# from backtest_bot import run_enhanced_backtests

# class EnhancedFineTuner:
#     def __init__(self, model_path="./finetuned_gpt2"):
#         self.model_path = model_path
#         self.training_data_path = "gpt2_massive_training_data.txt"
        
#     def load_training_data(self):
#         """Load massive training data"""
#         print("📥 Loading training data...")
        
#         samples = []
#         try:
#             with open(self.training_data_path, "r", encoding="utf-8") as f:
#                 for line in f:
#                     line = line.strip()
#                     if line and "<|endoftext|>" in line:
#                         samples.append(line)
            
#             print(f"✅ Loaded {len(samples)} training samples")
#             return samples
#         except Exception as e:
#             print(f"❌ Error loading training data: {e}")
#             return []
    
#     def prepare_datasets(self, texts, val_size=0.2):
#         """Prepare train/validation datasets"""
#         print("📊 Preparing datasets...")
        
#         # Split data
#         train_texts, val_texts = train_test_split(texts, test_size=val_size, random_state=42)
        
#         print(f"   Training samples: {len(train_texts)}")
#         print(f"   Validation samples: {len(val_texts)}")
        
#         return train_texts, val_texts
    
#     def k_fold_validation(self, texts, n_splits=5):
#         """Perform k-fold cross validation"""
#         print(f"🔍 Starting {n_splits}-fold cross validation...")
        
#         kf = KFold(n_splits=n_splits, shuffle=True, random_state=42)
#         fold_results = []
        
#         for fold, (train_idx, val_idx) in enumerate(kf.split(texts)):
#             print(f"\n📊 Fold {fold + 1}/{n_splits}")
            
#             train_texts = [texts[i] for i in train_idx]
#             val_texts = [texts[i] for i in val_idx]
            
#             print(f"   Training: {len(train_texts)} samples")
#             print(f"   Validation: {len(val_texts)} samples")
            
#             # Train model for this fold
#             fold_model_path = f"./fold_{fold+1}_model"
#             metrics = self.train_model(train_texts, val_texts, fold_model_path)
            
#             fold_results.append({
#                 "fold": fold + 1,
#                 "train_size": len(train_texts),
#                 "val_size": len(val_texts),
#                 "metrics": metrics
#             })
        
#         return fold_results
    
#     def train_model(self, train_texts, val_texts, output_dir=None):
#         """Train GPT-2 model"""
#         if output_dir is None:
#             output_dir = self.model_path
        
#         print("🤖 Loading GPT-2 Medium model...")
        
#         # Load tokenizer and model
#         tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
#         model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
        
#         # Set padding token
#         tokenizer.pad_token = tokenizer.eos_token
        
#         print("📝 Tokenizing data...")
        
#         def tokenize_function(examples):
#             tokens = tokenizer(
#                 examples["text"],
#                 truncation=True,
#                 max_length=512,
#                 padding="max_length",
#                 return_tensors="pt"
#             )
#             tokens["labels"] = tokens["input_ids"].clone()
#             return tokens
        
#         # Create datasets
#         train_dataset = Dataset.from_dict({"text": train_texts})
#         val_dataset = Dataset.from_dict({"text": val_texts})
        
#         tokenized_train = train_dataset.map(tokenize_function, batched=True, remove_columns=["text"])
#         tokenized_val = val_dataset.map(tokenize_function, batched=True, remove_columns=["text"])
        
#         print(f"✅ Training tokens: {len(tokenized_train)}")
#         print(f"✅ Validation tokens: {len(tokenized_val)}")
        
#         # Enhanced training arguments
#         training_args = TrainingArguments(
#             output_dir=output_dir,
#             overwrite_output_dir=True,  # Overwrite previous model
#             num_train_epochs=5,  # Increased for better learning
#             per_device_train_batch_size=2,
#             per_device_eval_batch_size=2,
#             warmup_steps=200,
#             weight_decay=0.01,
#             logging_dir='./logs',
#             logging_steps=100,
#             evaluation_strategy="epoch",
#             save_strategy="epoch",
#             load_best_model_at_end=True,
#             metric_for_best_model="eval_loss",
#             greater_is_better=False,
#             learning_rate=3e-5,
#             fp16=torch.cuda.is_available(),
#             save_total_limit=2,  # Keep only best 2 models
#             report_to=None  # Disable wandb/etc
#         )
        
#         # Initialize trainer
#         trainer = Trainer(
#             model=model,
#             args=training_args,
#             train_dataset=tokenized_train,
#             eval_dataset=tokenized_val,
#         )
        
#         print("🚀 Starting training...")
#         train_result = trainer.train()
        
#         # Save the best model
#         trainer.save_model()
#         tokenizer.save_pretrained(output_dir)
        
#         metrics = train_result.metrics
#         print(f"✅ Training completed. Loss: {metrics.get('train_loss', 'N/A')}")
        
#         return metrics
    
#     def backtest_model(self):
#         """Run comprehensive backtesting on the trained model"""
#         print("\n🧪 Running comprehensive backtesting...")
        
#         try:
#             results, overall_score = run_comprehensive_backtests()
            
#             backtest_results = {
#                 "overall_score": overall_score,
#                 "test_count": len(results),
#                 "details": results
#             }
            
#             return backtest_results
#         except Exception as e:
#             print(f"❌ Backtesting error: {e}")
#             return {"overall_score": 0, "test_count": 0, "error": str(e)}
    
#     def run_complete_training_pipeline(self):
#         """Run complete training pipeline with k-fold and backtesting"""
#         print("🚀 Starting Complete Training Pipeline")
#         print("=" * 50)
        
#         # Step 1: Load training data
#         training_texts = self.load_training_data()
#         if not training_texts:
#             print("❌ No training data found. Please generate training data first.")
#             return
        
#         # Step 2: Perform k-fold validation (optional - for analysis)
#         if len(training_texts) >= 100:
#             print("\n📊 Performing k-fold validation analysis...")
#             kfold_results = self.k_fold_validation(training_texts[:1000], n_splits=3)  # Smaller subset for speed
            
#             # Save k-fold results
#             with open("kfold_results.json", "w") as f:
#                 json.dump(kfold_results, f, indent=2)
#             print("💾 Saved k-fold results to kfold_results.json")
        
#         # Step 3: Train final model on all data
#         print("\n🎯 Training final model on complete dataset...")
#         train_texts, val_texts = self.prepare_datasets(training_texts, val_size=0.1)
#         final_metrics = self.train_model(train_texts, val_texts, self.model_path)
        
#         # Step 4: Backtest the trained model
#         print("\n🔍 Backtesting trained model...")
#         backtest_results = self.backtest_model()
        
#         # Step 5: Generate training report
#         report = {
#             "training_data": {
#                 "total_samples": len(training_texts),
#                 "train_samples": len(train_texts),
#                 "val_samples": len(val_texts)
#             },
#             "training_metrics": final_metrics,
#             "backtest_results": backtest_results,
#             "model_path": self.model_path,
#             "timestamp": str(np.datetime64('now'))
#         }
        
#         # Save comprehensive report
#         with open("training_report.json", "w") as f:
#             json.dump(report, f, indent=2, default=str)
        
#         print("\n🎉 Training Pipeline Completed!")
#         print("=" * 50)
#         print(f"📊 Training Samples: {len(training_texts)}")
#         print(f"🤖 Model Saved: {self.model_path}")
#         print(f"🧪 Backtest Score: {backtest_results.get('overall_score', 0):.2f}")
#         print(f"📄 Report: training_report.json")
        
#         # Recommendations
#         score = backtest_results.get('overall_score', 0)
#         if score >= 0.85:
#             print("✅ Excellent! Model is ready for production.")
#         elif score >= 0.75:
#             print("⚠️ Good performance. Consider additional fine-tuning.")
#         else:
#             print("❌ Needs improvement. Review training data and retrain.")

# def main():
#     # Check if training data exists
#     if not os.path.exists("gpt2_massive_training_data.txt"):
#         print("❌ Training data not found. Generating massive training data...")
#         from create_massive_training_data import main as generate_data
#         generate_data()
    
#     # Run complete training pipeline
#     trainer = EnhancedFineTuner()
#     trainer.run_complete_training_pipeline()

# if __name__ == "__main__":
#     main()




# # gpu_finetune_gpt2.py
# """
# GPU-Enhanced fine-tuning with CUDA support
# """

# import os
# import json
# import numpy as np
# from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
# from datasets import Dataset
# import torch
# from sklearn.model_selection import KFold, train_test_split
# from backtest_bot import run_gpu_enhanced_backtests

# class GPUEnhancedFineTuner:
#     def __init__(self, model_path="./finetuned_gpt2"):
#         self.model_path = model_path
#         self.training_data_path = "gpt2_massive_training_data.txt"
#         self.device = self.setup_device()
        
#     def setup_device(self):
#         """Setup the best available device"""
#         if torch.cuda.is_available():
#             device = torch.device("cuda")
#             gpu_name = torch.cuda.get_device_name(0)
#             print(f"🎯 Using GPU: {gpu_name}")
#             print(f"🎯 CUDA Version: {torch.version.cuda}")
#             print(f"🎯 Available GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
#         else:
#             device = torch.device("cpu")
#             print("❌ No GPU available, using CPU")
        
#         return device
    
#     def load_training_data(self):
#         """Load massive training data"""
#         print("📥 Loading training data...")
        
#         samples = []
#         try:
#             with open(self.training_data_path, "r", encoding="utf-8") as f:
#                 for line in f:
#                     line = line.strip()
#                     if line and "<|endoftext|>" in line:
#                         samples.append(line)
            
#             print(f"✅ Loaded {len(samples)} training samples")
#             return samples
#         except Exception as e:
#             print(f"❌ Error loading training data: {e}")
#             return []
    
#     def prepare_datasets(self, texts, val_size=0.2):
#         """Prepare train/validation datasets"""
#         print("📊 Preparing datasets...")
        
#         # Split data
#         train_texts, val_texts = train_test_split(texts, test_size=val_size, random_state=42)
        
#         print(f"   Training samples: {len(train_texts)}")
#         print(f"   Validation samples: {len(val_texts)}")
        
#         return train_texts, val_texts
    
#     def train_model(self, train_texts, val_texts, output_dir=None):
#         """Train GPT-2 model with GPU optimization"""
#         if output_dir is None:
#             output_dir = self.model_path
        
#         print("🤖 Loading GPT-2 Medium model...")
        
#         # Load tokenizer and model
#         tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
#         model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
        
#         # Move model to GPU
#         model = model.to(self.device)
        
#         # Set padding token
#         tokenizer.pad_token = tokenizer.eos_token
        
#         print("📝 Tokenizing data...")
        
#         def tokenize_function(examples):
#             tokens = tokenizer(
#                 examples["text"],
#                 truncation=True,
#                 max_length=512,
#                 padding="max_length",
#                 return_tensors="pt"
#             )
#             tokens["labels"] = tokens["input_ids"].clone()
#             return tokens
        
#         # Create datasets
#         train_dataset = Dataset.from_dict({"text": train_texts})
#         val_dataset = Dataset.from_dict({"text": val_texts})
        
#         tokenized_train = train_dataset.map(tokenize_function, batched=True, remove_columns=["text"])
#         tokenized_val = val_dataset.map(tokenize_function, batched=True, remove_columns=["text"])
        
#         print(f"✅ Training tokens: {len(tokenized_train)}")
#         print(f"✅ Validation tokens: {len(tokenized_val)}")
        
#         # Adaptive training arguments based on hardware
#         is_cuda = torch.cuda.is_available()
#         training_args = TrainingArguments(
#             output_dir=output_dir,
#             overwrite_output_dir=True,
#             num_train_epochs=3 if not is_cuda else 5,  # Fewer epochs for CPU
#             per_device_train_batch_size=1 if not is_cuda else 4,  # Smaller batch for CPU
#             per_device_eval_batch_size=1 if not is_cuda else 4,   # Smaller batch for CPU
#             gradient_accumulation_steps=4 if not is_cuda else 2,   # More accumulation for CPU
#             warmup_steps=200,
#             weight_decay=0.01,
#             logging_dir='./logs',
#             logging_steps=50,
#             evaluation_strategy="epoch",
#             save_strategy="epoch",
#             load_best_model_at_end=True,
#             metric_for_best_model="eval_loss",
#             greater_is_better=False,
#             learning_rate=3e-5,
#             fp16=torch.cuda.is_available(),  # Enable mixed precision only on GPU
#             dataloader_pin_memory=torch.cuda.is_available(),  # Only on GPU
#             dataloader_num_workers=0 if not torch.cuda.is_available() else 2,  # 0 for CPU
#             save_total_limit=2,
#             report_to=None,
#             gradient_checkpointing=torch.cuda.is_available(),  # Only on GPU for memory savings
#         )
        
#         # Initialize trainer
#         trainer = Trainer(
#             model=model,
#             args=training_args,
#             train_dataset=tokenized_train,
#             eval_dataset=tokenized_val,
#         )
        
#         print("🚀 Starting GPU training...")
        
#         # Clear GPU cache
#         if torch.cuda.is_available():
#             torch.cuda.empty_cache()
        
#         train_result = trainer.train()
        
#         # Save the best model
#         trainer.save_model()
#         tokenizer.save_pretrained(output_dir)
        
#         metrics = train_result.metrics
#         print(f"✅ Training completed. Final Loss: {metrics.get('train_loss', 'N/A')}")
        
#         return metrics
    
#     def backtest_model(self):
#         """Run comprehensive backtesting on the trained model"""
#         print("\n🧪 Running comprehensive backtesting...")
        
#         try:
#             results, overall_score = run_gpu_enhanced_backtests()
            
#             backtest_results = {
#                 "overall_score": overall_score,
#                 "test_count": len(results),
#                 "details": results
#             }
            
#             return backtest_results
#         except Exception as e:
#             print(f"❌ Backtesting error: {e}")
#             return {"overall_score": 0, "test_count": 0, "error": str(e)}
    
#     def run_complete_training_pipeline(self):
#         """Run complete training pipeline with GPU optimization"""
#         print("🚀 Starting GPU Training Pipeline")
#         print("=" * 50)
        
#         # Step 1: Load training data
#         training_texts = self.load_training_data()
#         if not training_texts:
#             print("❌ No training data found. Please generate training data first.")
#             return
        
#         # Step 2: Train final model on all data
#         print("\n🎯 Training final model on complete dataset...")
#         train_texts, val_texts = self.prepare_datasets(training_texts, val_size=0.1)
#         final_metrics = self.train_model(train_texts, val_texts, self.model_path)
        
#         # Step 3: Backtest the trained model
#         print("\n🔍 Backtesting trained model...")
#         backtest_results = self.backtest_model()
        
#         # Step 4: Generate training report
#         report = {
#             "training_data": {
#                 "total_samples": len(training_texts),
#                 "train_samples": len(train_texts),
#                 "val_samples": len(val_texts)
#             },
#             "training_metrics": final_metrics,
#             "backtest_results": backtest_results,
#             "model_path": self.model_path,
#             "device": str(self.device),
#             "timestamp": str(np.datetime64('now'))
#         }
        
#         # Save comprehensive report
#         with open("gpu_training_report.json", "w") as f:
#             json.dump(report, f, indent=2, default=str)
        
#         print("\n🎉 GPU Training Pipeline Completed!")
#         print("=" * 50)
#         print(f"📊 Training Samples: {len(training_texts)}")
#         print(f"🤖 Model Saved: {self.model_path}")
#         print(f"⚡ Device Used: {self.device}")
#         print(f"🧪 Backtest Score: {backtest_results.get('overall_score', 0):.2f}")
#         print(f"📄 Report: gpu_training_report.json")

# def main():
#     # Check if training data exists
#     if not os.path.exists("gpt2_massive_training_data.txt"):
#         print("❌ Training data not found. Generating training data...")
#         from create_massive_training_data import main as generate_data
#         generate_data()
    
#     # Run complete training pipeline
#     trainer = GPUEnhancedFineTuner()
#     trainer.run_complete_training_pipeline()

# if __name__ == "__main__":
#     main()


# gpu_finetune_gpt2.py
"""
GPU-Enhanced fine-tuning with CUDA support and K-Fold Cross Validation
"""

import os
import json
import numpy as np
from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
from datasets import Dataset
import torch
from sklearn.model_selection import KFold, train_test_split
from backtest_bot import run_gpu_enhanced_backtests

class GPUEnhancedFineTuner:
    def __init__(self, model_path="./finetuned_gpt2"):
        self.model_path = model_path
        self.training_data_path = "gpt2_massive_training_data.txt"
        self.device = self.setup_device()
        
    def setup_device(self):
        """Setup the best available device"""
        if torch.cuda.is_available():
            device = torch.device("cuda")
            gpu_name = torch.cuda.get_device_name(0)
            print(f"🎯 Using GPU: {gpu_name}")
            print(f"🎯 CUDA Version: {torch.version.cuda}")
            print(f"🎯 Available GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
        else:
            device = torch.device("cpu")
            print("❌ No GPU available, using CPU")
        
        return device
    
    def load_training_data(self):
        """Load massive training data"""
        print("📥 Loading training data...")
        
        samples = []
        try:
            with open(self.training_data_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and "<|endoftext|>" in line:
                        samples.append(line)
            
            print(f"✅ Loaded {len(samples)} training samples")
            return samples
        except Exception as e:
            print(f"❌ Error loading training data: {e}")
            return []
    
    def prepare_datasets(self, texts, val_size=0.2):
        """Prepare train/validation datasets"""
        print("📊 Preparing datasets...")
        
        # Split data
        train_texts, val_texts = train_test_split(texts, test_size=val_size, random_state=42)
        
        print(f"   Training samples: {len(train_texts)}")
        print(f"   Validation samples: {len(val_texts)}")
        
        return train_texts, val_texts
    
    def k_fold_cross_validation(self, texts, n_splits=5, sample_limit=None):
        """Perform k-fold cross validation with optional sampling"""
        print(f"🔍 Starting {n_splits}-fold cross validation...")
        
        # Limit samples for faster validation if needed
        if sample_limit and len(texts) > sample_limit:
            print(f"📊 Using {sample_limit} samples for k-fold validation")
            texts = texts[:sample_limit]
        
        kf = KFold(n_splits=n_splits, shuffle=True, random_state=42)
        fold_results = []
        
        for fold, (train_idx, val_idx) in enumerate(kf.split(texts)):
            print(f"\n📊 Fold {fold + 1}/{n_splits}")
            
            train_texts = [texts[i] for i in train_idx]
            val_texts = [texts[i] for i in val_idx]
            
            print(f"   Training: {len(train_texts)} samples")
            print(f"   Validation: {len(val_texts)} samples")
            
            # Train and evaluate this fold
            fold_model_path = f"./fold_{fold+1}_model"
            metrics = self.train_model(train_texts, val_texts, fold_model_path)
            
            fold_results.append({
                "fold": fold + 1,
                "train_size": len(train_texts),
                "val_size": len(val_texts),
                "metrics": metrics,
                "model_path": fold_model_path
            })
            
            # Clean up fold model to save space (keep only the final model)
            if fold < n_splits - 1:  # Don't delete the last fold yet
                try:
                    import shutil
                    if os.path.exists(fold_model_path):
                        shutil.rmtree(fold_model_path)
                        print(f"   🗑️  Cleaned up fold {fold + 1} model")
                except:
                    print(f"   ⚠️  Could not clean up fold {fold + 1} model")
        
        return fold_results
    
    def analyze_kfold_results(self, kfold_results):
        """Analyze and summarize k-fold cross validation results"""
        print("\n📈 K-Fold Cross Validation Analysis")
        print("=" * 50)
        
        train_losses = []
        eval_losses = []
        
        for result in kfold_results:
            metrics = result.get('metrics', {})
            train_loss = metrics.get('train_loss', float('nan'))
            eval_loss = metrics.get('eval_loss', float('nan'))
            
            train_losses.append(train_loss)
            eval_losses.append(eval_loss)
            
            print(f"📊 Fold {result['fold']}:")
            print(f"   Train Loss: {train_loss:.4f}")
            print(f"   Eval Loss:  {eval_loss:.4f}")
            print(f"   Samples: {result['train_size']} train, {result['val_size']} val")
        
        # Calculate statistics
        if train_losses and eval_losses:
            avg_train_loss = np.nanmean(train_losses)
            avg_eval_loss = np.nanmean(eval_losses)
            std_train_loss = np.nanstd(train_losses)
            std_eval_loss = np.nanstd(eval_losses)
            
            print(f"\n📊 Summary:")
            print(f"   Average Train Loss: {avg_train_loss:.4f} ± {std_train_loss:.4f}")
            print(f"   Average Eval Loss:  {avg_eval_loss:.4f} ± {std_eval_loss:.4f}")
            print(f"   Overfitting (Eval - Train): {avg_eval_loss - avg_train_loss:.4f}")
            
            # Find best fold
            best_fold_idx = np.nanargmin(eval_losses)
            best_fold = kfold_results[best_fold_idx]
            print(f"   Best Fold: {best_fold['fold']} (Eval Loss: {eval_losses[best_fold_idx]:.4f})")
            
            return {
                "avg_train_loss": avg_train_loss,
                "avg_eval_loss": avg_eval_loss,
                "std_train_loss": std_train_loss,
                "std_eval_loss": std_eval_loss,
                "best_fold": best_fold['fold'],
                "best_eval_loss": eval_losses[best_fold_idx]
            }
        
        return {}
    
    def train_model(self, train_texts, val_texts, output_dir=None):
        """Train GPT-2 model with GPU optimization"""
        if output_dir is None:
            output_dir = self.model_path
        
        print("🤖 Loading GPT-2 Medium model...")
        
        # Clear GPU cache before training
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        
        # Load tokenizer and model
        tokenizer = GPT2Tokenizer.from_pretrained("gpt2-medium")
        model = GPT2LMHeadModel.from_pretrained("gpt2-medium")
        
        # Move model to GPU
        model = model.to(self.device)
        
        # Set padding token
        tokenizer.pad_token = tokenizer.eos_token
        
        print("📝 Tokenizing data...")
        
        def tokenize_function(examples):
            tokens = tokenizer(
                examples["text"],
                truncation=True,
                max_length=512,
                padding="max_length",
                return_tensors="pt"
            )
            tokens["labels"] = tokens["input_ids"].clone()
            return tokens
        
        # Create datasets
        train_dataset = Dataset.from_dict({"text": train_texts})
        val_dataset = Dataset.from_dict({"text": val_texts})
        
        tokenized_train = train_dataset.map(tokenize_function, batched=True, remove_columns=["text"])
        tokenized_val = val_dataset.map(tokenize_function, batched=True, remove_columns=["text"])
        
        print(f"✅ Training tokens: {len(tokenized_train)}")
        print(f"✅ Validation tokens: {len(tokenized_val)}")
        
        # Adaptive training arguments based on hardware
        is_cuda = torch.cuda.is_available()
        training_args = TrainingArguments(
            output_dir=output_dir,
            overwrite_output_dir=True,
            num_train_epochs=3 if not is_cuda else 4,  # Slightly fewer for k-fold
            per_device_train_batch_size=1 if not is_cuda else 4,
            per_device_eval_batch_size=1 if not is_cuda else 4,
            gradient_accumulation_steps=4 if not is_cuda else 2,
            warmup_steps=100,  # Reduced for k-fold
            weight_decay=0.01,
            logging_dir='./logs',
            logging_steps=25,  # More frequent logging for k-fold
            evaluation_strategy="epoch",
            save_strategy="epoch",
            load_best_model_at_end=True,
            metric_for_best_model="eval_loss",
            greater_is_better=False,
            learning_rate=3e-5,
            fp16=is_cuda,
            dataloader_pin_memory=is_cuda,
            dataloader_num_workers=0 if not is_cuda else 2,
            save_total_limit=1,  # Only keep best model for k-fold
            report_to=None,
            gradient_checkpointing=is_cuda,
        )
        
        # Initialize trainer
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=tokenized_train,
            eval_dataset=tokenized_val,
        )
        
        print(f"🚀 Starting training for {output_dir}...")
        
        train_result = trainer.train()
        
        # Save the best model
        trainer.save_model()
        tokenizer.save_pretrained(output_dir)
        
        metrics = train_result.metrics
        print(f"✅ Training completed. Final Loss: {metrics.get('train_loss', 'N/A'):.4f}")
        
        return metrics
    
    def backtest_model(self):
        """Run comprehensive backtesting on the trained model"""
        print("\n🧪 Running comprehensive backtesting...")
        
        try:
            results, overall_score = run_gpu_enhanced_backtests()
            
            backtest_results = {
                "overall_score": overall_score,
                "test_count": len(results),
                "details": results
            }
            
            return backtest_results
        except Exception as e:
            print(f"❌ Backtesting error: {e}")
            return {"overall_score": 0, "test_count": 0, "error": str(e)}
    
    def run_complete_training_pipeline(self, use_kfold=True, k_folds=3):
        """Run complete training pipeline with GPU optimization and optional k-fold"""
        print("🚀 Starting GPU Training Pipeline")
        print("=" * 50)
        
        # Step 1: Load training data
        training_texts = self.load_training_data()
        if not training_texts:
            print("❌ No training data found. Please generate training data first.")
            return
        
        kfold_results = None
        kfold_analysis = None
        
        # Step 2: Perform k-fold cross validation (optional)
        if use_kfold and len(training_texts) >= 100:
            print(f"\n🎯 Performing {k_folds}-fold cross validation...")
            kfold_results = self.k_fold_cross_validation(
                training_texts, 
                n_splits=k_folds, 
                sample_limit=2000  # Limit for faster validation
            )
            
            kfold_analysis = self.analyze_kfold_results(kfold_results)
            
            # Save k-fold results
            with open("kfold_results.json", "w") as f:
                json.dump({
                    "kfold_results": kfold_results,
                    "kfold_analysis": kfold_analysis,
                    "timestamp": str(np.datetime64('now'))
                }, f, indent=2, default=str)
            print("💾 Saved k-fold results to kfold_results.json")
        
        # Step 3: Train final model on all data
        print("\n🎯 Training final model on complete dataset...")
        train_texts, val_texts = self.prepare_datasets(training_texts, val_size=0.1)
        final_metrics = self.train_model(train_texts, val_texts, self.model_path)
        
        # Step 4: Backtest the trained model
        print("\n🔍 Backtesting trained model...")
        backtest_results = self.backtest_model()
        
        # Step 5: Generate comprehensive training report
        report = {
            "training_data": {
                "total_samples": len(training_texts),
                "train_samples": len(train_texts),
                "val_samples": len(val_texts)
            },
            "training_metrics": final_metrics,
            "backtest_results": backtest_results,
            "model_path": self.model_path,
            "device": str(self.device),
            "kfold_used": use_kfold,
            "kfold_analysis": kfold_analysis,
            "timestamp": str(np.datetime64('now'))
        }
        
        # Save comprehensive report
        with open("gpu_training_report.json", "w") as f:
            json.dump(report, f, indent=2, default=str)
        
        print("\n🎉 GPU Training Pipeline Completed!")
        print("=" * 50)
        print(f"📊 Training Samples: {len(training_texts)}")
        print(f"🤖 Model Saved: {self.model_path}")
        print(f"⚡ Device Used: {self.device}")
        print(f"🎯 K-Fold Used: {use_kfold} ({k_folds} folds)" if use_kfold else "🎯 K-Fold Used: No")
        if kfold_analysis:
            print(f"📈 Best K-Fold Loss: {kfold_analysis.get('best_eval_loss', 'N/A'):.4f}")
        print(f"🧪 Backtest Score: {backtest_results.get('overall_score', 0):.2f}")
        print(f"📄 Report: gpu_training_report.json")
        
        # Performance recommendations
        self._provide_recommendations(backtest_results, kfold_analysis)
    
    def _provide_recommendations(self, backtest_results, kfold_analysis):
        """Provide training recommendations based on results"""
        print(f"\n💡 RECOMMENDATIONS:")
        
        backtest_score = backtest_results.get('overall_score', 0)
        
        if backtest_score >= 0.85:
            print("   ✅ Excellent! Model is production-ready.")
        elif backtest_score >= 0.75:
            print("   ⚠️ Good performance. Consider:")
            print("      - More training data")
            print("      - Additional fine-tuning epochs")
        elif backtest_score >= 0.65:
            print("   🔄 Needs improvement. Consider:")
            print("      - Reviewing training data quality")
            print("      - Increasing model capacity")
            print("      - More extensive hyperparameter tuning")
        else:
            print("   ❌ Significant improvement needed. Consider:")
            print("      - Major training data overhaul")
            print("      - Different model architecture")
            print("      - Professional consultation")
        
        if kfold_analysis:
            overfitting = kfold_analysis.get('avg_eval_loss', 0) - kfold_analysis.get('avg_train_loss', 0)
            if overfitting > 0.1:
                print(f"   📊 Overfitting detected: {overfitting:.4f}")
                print("      - Consider regularization techniques")
                print("      - Reduce model complexity")
                print("      - Add more training data")

def main():
    # Check if training data exists
    if not os.path.exists("gpt2_massive_training_data.txt"):
        print("❌ Training data not found. Generating training data...")
        from create_training_data import main as generate_data
        generate_data()
    
    # Run complete training pipeline with k-fold validation
    trainer = GPUEnhancedFineTuner()
    
    # You can disable k-fold for faster training by setting use_kfold=False
    trainer.run_complete_training_pipeline(
        use_kfold=True,    # Enable k-fold cross validation
        k_folds=3          # Use 3 folds for balance between speed and reliability
    )

if __name__ == "__main__":
    main()

