"""
Test if Flan-T5-Large downloads correctly
"""

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

print("🤖 Testing Flan-T5-Large download...")
print("⏳ This will download ~3GB on first run...\n")

try:
    model_name = "google/flan-t5-large"
    
    print(f"📥 Downloading tokenizer from {model_name}...")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    print("✅ Tokenizer loaded\n")
    
    print(f"📥 Downloading model from {model_name}...")
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    print("✅ Model loaded\n")
    
    # Test generation
    print("🧪 Testing generation...")
    test_prompt = "Answer this question: What is 2+2?"
    inputs = tokenizer(test_prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=50)
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    print(f"Test response: {response}")
    print("\n✅ Model working correctly!")
    print(f"Model size: ~{sum(p.numel() for p in model.parameters()) / 1e6:.0f}M parameters")
    
    if torch.cuda.is_available():
        print(f"🎮 GPU available: {torch.cuda.get_device_name(0)}")
    else:
        print("💻 Using CPU (GPU not available)")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()