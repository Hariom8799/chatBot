# # backtest_bot.py
# """
# Enhanced backtesting with more comprehensive tests
# """

# from enhanced_sales_bot import StableEnhancedSalesBot

# def run_enhanced_backtests():
#     """Run enhanced backtesting with more test cases"""
    
#     test_cases = [
#         # Service Inquiries
#         {
#             "name": "General Services Inquiry",
#             "input": "What services do you offer?",
#             "expected_keywords": ["website", "mobile", "development", "services", "solutions"],
#             "should_handoff": False
#         },
#         {
#             "name": "Specific Web Development",
#             "input": "Do you do website development?",
#             "expected_keywords": ["website", "development", "e-commerce", "custom", "design"],
#             "should_handoff": False
#         },
#         {
#             "name": "Mobile App Development",
#             "input": "Can you build a mobile app?",
#             "expected_keywords": ["mobile", "app", "ios", "android", "development"],
#             "should_handoff": False
#         },
        
#         # Pricing Inquiries (Should trigger handoff)
#         {
#             "name": "General Pricing",
#             "input": "How much does it cost?",
#             "expected_keywords": ["pricing", "specialist", "email", "contact", "quote"],
#             "should_handoff": True
#         },
#         {
#             "name": "Website Pricing",
#             "input": "How much for a website?",
#             "expected_keywords": ["website", "development", "costs", "email", "consultation"],
#             "should_handoff": True
#         },
#         {
#             "name": "Service-specific Pricing",
#             "input": "What's the cost of mobile app development?",
#             "expected_keywords": ["mobile", "app", "pricing", "specialist", "quote"],
#             "should_handoff": True
#         },
        
#         # Industry-specific Inquiries
#         {
#             "name": "Healthcare Industry",
#             "input": "Do you have healthcare software experience?",
#             "expected_keywords": ["healthcare", "experience", "solutions", "software", "projects"],
#             "should_handoff": False
#         },
#         {
#             "name": "FinTech Solutions",
#             "input": "We need FinTech software development",
#             "expected_keywords": ["fintech", "solutions", "development", "experience", "software"],
#             "should_handoff": False
#         },
        
#         # Technology Stack
#         {
#             "name": "Technology Inquiry",
#             "input": "What technologies do you use?",
#             "expected_keywords": ["technologies", "react", "node", "python", "stack"],
#             "should_handoff": False
#         },
        
#         # Portfolio Requests
#         {
#             "name": "Portfolio Request",
#             "input": "Show me your previous work",
#             "expected_keywords": ["portfolio", "projects", "case studies", "work", "examples"],
#             "should_handoff": False
#         },
        
#         # Process Inquiries
#         {
#             "name": "Process Inquiry",
#             "input": "How does your development process work?",
#             "expected_keywords": ["process", "development", "agile", "phases", "methodology"],
#             "should_handoff": False
#         },
        
#         # Contact Scenarios
#         {
#             "name": "Project Initiation",
#             "input": "I want to start a project",
#             "expected_keywords": ["start", "project", "email", "consultation", "contact"],
#             "should_handoff": False
#         },
        
#         # Out-of-Context (Should handoff)
#         {
#             "name": "Product Sales Inquiry",
#             "input": "I want to buy a laptop",
#             "expected_keywords": ["technology", "services", "software", "development", "solutions"],
#             "should_handoff": True
#         },
#         {
#             "name": "Weather Inquiry",
#             "input": "What's the weather today?",
#             "expected_keywords": ["technology", "services", "business", "project", "solutions"],
#             "should_handoff": True
#         },
#         {
#             "name": "General Off-topic",
#             "input": "Tell me a joke",
#             "expected_keywords": ["technology", "services", "help", "business", "solutions"],
#             "should_handoff": True
#         }
#     ]
    
#     print("🧪 ENHANCED COMPREHENSIVE BACKTESTING...")
#     print("=" * 60)
    
#     bot = StableEnhancedSalesBot()
#     results = []
    
#     for test in test_cases:
#         print(f"\n🔍 Testing: {test['name']}")
#         print(f"   Input: '{test['input']}'")
        
#         result = bot.process_user_input(test['input'])
        
#         # Check keywords
#         keyword_matches = 0
#         response_lower = result['response'].lower()
#         for keyword in test['expected_keywords']:
#             if keyword.lower() in response_lower:
#                 keyword_matches += 1
        
#         keyword_score = keyword_matches / len(test['expected_keywords'])
        
#         # Check handoff
#         handoff_correct = result['handoff_triggered'] == test['should_handoff']
        
#         test_result = {
#             "name": test['name'],
#             "keyword_score": keyword_score,
#             "handoff_correct": handoff_correct,
#             "overall_score": (keyword_score + (1 if handoff_correct else 0)) / 2,
#             "response_preview": result['response'][:100] + "...",
#             "handoff_expected": test['should_handoff'],
#             "handoff_actual": result['handoff_triggered']
#         }
        
#         results.append(test_result)
        
#         print(f"   ✅ Keyword Score: {keyword_score:.2f}")
#         print(f"   ✅ Handoff: Expected {test['should_handoff']}, Got {result['handoff_triggered']}")
#         print(f"   📝 Response: {test_result['response_preview']}")
    
#     # Calculate overall scores
#     overall_keyword = sum(r['keyword_score'] for r in results) / len(results)
#     overall_handoff = sum(1 for r in results if r['handoff_correct']) / len(results)
#     overall_score = (overall_keyword + overall_handoff) / 2
    
#     print("\n" + "=" * 60)
#     print("📊 ENHANCED BACKTEST RESULTS")
#     print("=" * 60)
    
#     print(f"\n🎯 OVERALL PERFORMANCE:")
#     print(f"   Keyword Relevance: {overall_keyword:.2f}/1.00")
#     print(f"   Handoff Accuracy: {overall_handoff:.2f}/1.00") 
#     print(f"   OVERALL SCORE: {overall_score:.2f}/1.00")
    
#     # Detailed analysis
#     print(f"\n🔍 DETAILED ANALYSIS:")
    
#     # Handoff effectiveness
#     pricing_tests = [r for r in results if "pricing" in r['name'].lower()]
#     if pricing_tests:
#         pricing_handoff = sum(1 for r in pricing_tests if r['handoff_correct']) / len(pricing_tests)
#         print(f"   Pricing Handoff Accuracy: {pricing_handoff:.2f}")
    
#     # Service knowledge
#     service_tests = [r for r in results if "service" in r['name'].lower() or "development" in r['name'].lower()]
#     if service_tests:
#         service_score = sum(r['keyword_score'] for r in service_tests) / len(service_tests)
#         print(f"   Service Knowledge: {service_score:.2f}")
    
#     # Out-of-context handling
#     ooc_tests = [r for r in results if "out-of-context" in r['name'].lower() or "off-topic" in r['name'].lower()]
#     if ooc_tests:
#         ooc_handoff = sum(1 for r in ooc_tests if r['handoff_correct']) / len(ooc_tests)
#         print(f"   Out-of-context Handoff: {ooc_handoff:.2f}")
    
#     print(f"\n💡 RECOMMENDATIONS:")
#     if overall_score >= 0.85:
#         print("   ✅ Excellent! Model is production-ready.")
#     elif overall_score >= 0.75:
#         print("   ⚠️ Good performance. Consider minor improvements.")
#     elif overall_score >= 0.65:
#         print("   🔄 Needs improvement. Review training data.")
#     else:
#         print("   ❌ Significant improvement needed.")
    
#     # Save detailed results
#     with open("enhanced_backtest_results.json", "w") as f:
#         import json
#         json.dump({
#             "overall_score": overall_score,
#             "detailed_results": results,
#             "summary": {
#                 "total_tests": len(results),
#                 "keyword_score": overall_keyword,
#                 "handoff_accuracy": overall_handoff
#             }
#         }, f, indent=2)
    
#     print(f"\n📄 Detailed results saved to: enhanced_backtest_results.json")
    
#     return results, overall_score

# if __name__ == "__main__":
#     results, score = run_enhanced_backtests()



# gpu_backtest_bot.py
"""
GPU-Enhanced backtesting with CUDA support
"""

from enhanced_sales_bot import StableEnhancedSalesBot
import torch

def setup_gpu_backtest():
    """Setup GPU for backtesting"""
    if torch.cuda.is_available():
        print(f"🎯 Backtesting with GPU: {torch.cuda.get_device_name(0)}")
        print(f"🎯 GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
    else:
        print("❌ No GPU available for backtesting")

def run_gpu_enhanced_backtests():
    """Run enhanced backtesting with GPU support"""
    
    test_cases = [
        # Service Inquiries
        {
            "name": "General Services Inquiry",
            "input": "What services do you offer?",
            "expected_keywords": ["website", "mobile", "development", "services", "solutions"],
            "should_handoff": False
        },
        {
            "name": "Specific Web Development",
            "input": "Do you do website development?",
            "expected_keywords": ["website", "development", "e-commerce", "custom", "design"],
            "should_handoff": False
        },
        # Pricing Inquiries (Should trigger handoff)
        {
            "name": "General Pricing",
            "input": "How much does it cost?",
            "expected_keywords": ["pricing", "specialist", "email", "contact", "quote"],
            "should_handoff": True
        },
        {
            "name": "Website Pricing",
            "input": "How much for a website?",
            "expected_keywords": ["website", "development", "costs", "email", "consultation"],
            "should_handoff": True
        },
        # Out-of-Context (Should handoff)
        {
            "name": "Product Sales Inquiry",
            "input": "I want to buy a laptop",
            "expected_keywords": ["technology", "services", "software", "development", "solutions"],
            "should_handoff": True
        },
    ]
    
    print("🧪 GPU ENHANCED BACKTESTING...")
    print("=" * 60)
    
    setup_gpu_backtest()
    
    bot = StableEnhancedSalesBot()
    results = []
    
    for test in test_cases:
        print(f"\n🔍 Testing: {test['name']}")
        print(f"   Input: '{test['input']}'")
        
        result = bot.process_user_input(test['input'])
        
        # Check keywords
        keyword_matches = 0
        response_lower = result['response'].lower()
        for keyword in test['expected_keywords']:
            if keyword.lower() in response_lower:
                keyword_matches += 1
        
        keyword_score = keyword_matches / len(test['expected_keywords'])
        
        # Check handoff
        handoff_correct = result['handoff_triggered'] == test['should_handoff']
        
        test_result = {
            "name": test['name'],
            "keyword_score": keyword_score,
            "handoff_correct": handoff_correct,
            "overall_score": (keyword_score + (1 if handoff_correct else 0)) / 2,
            "response_preview": result['response'][:100] + "...",
            "handoff_expected": test['should_handoff'],
            "handoff_actual": result['handoff_triggered']
        }
        
        results.append(test_result)
        
        print(f"   ✅ Keyword Score: {keyword_score:.2f}")
        print(f"   ✅ Handoff: Expected {test['should_handoff']}, Got {result['handoff_triggered']}")
    
    # Calculate overall scores
    overall_keyword = sum(r['keyword_score'] for r in results) / len(results)
    overall_handoff = sum(1 for r in results if r['handoff_correct']) / len(results)
    overall_score = (overall_keyword + overall_handoff) / 2
    
    print("\n" + "=" * 60)
    print("📊 GPU BACKTEST RESULTS")
    print("=" * 60)
    
    print(f"\n🎯 OVERALL PERFORMANCE:")
    print(f"   Keyword Relevance: {overall_keyword:.2f}/1.00")
    print(f"   Handoff Accuracy: {overall_handoff:.2f}/1.00") 
    print(f"   OVERALL SCORE: {overall_score:.2f}/1.00")
    
    # Save detailed results
    with open("gpu_backtest_results.json", "w") as f:
        import json
        json.dump({
            "overall_score": overall_score,
            "detailed_results": results,
            "gpu_info": {
                "cuda_available": torch.cuda.is_available(),
                "gpu_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "None"
            }
        }, f, indent=2)
    
    print(f"\n📄 GPU Backtest results saved to: gpu_backtest_results.json")
    
    return results, overall_score

if __name__ == "__main__":
    results, score = run_gpu_enhanced_backtests()