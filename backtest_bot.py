# # backtest_bot.py
# """
# Backtesting script to evaluate bot performance
# """

# from enhanced_sales_bot import EnhancedSalesBot

# def run_backtest_tests():
#     test_cases = [
#         {
#             "name": "Service Inquiry",
#             "input": "What services do you offer?",
#             "expected_keywords": ["website", "mobile", "development", "services"],
#             "should_handoff": False
#         },
#         {
#             "name": "Pricing Inquiry",
#             "input": "How much does a website cost?",
#             "expected_keywords": ["pricing", "specialist", "email", "contact"],
#             "should_handoff": True
#         },
#         {
#             "name": "Portfolio Request",
#             "input": "Show me your previous work",
#             "expected_keywords": ["portfolio", "case studies", "projects"],
#             "should_handoff": False
#         },
#         {
#             "name": "Industry Specific",
#             "input": "Do you build healthcare software?",
#             "expected_keywords": ["healthcare", "experience", "compliance"],
#             "should_handoff": False
#         },
#         {
#             "name": "Contact Information",
#             "input": "My email is test@example.com",
#             "expected_keywords": ["thank you", "contact", "specialist"],
#             "should_handoff": True
#         },
#         {
#             "name": "Out of Context",
#             "input": "What's the weather today?",
#             "expected_keywords": ["technology", "services", "business"],
#             "should_handoff": False
#         }
#     ]
    
#     print("🧪 Running Backtests...")
#     bot = EnhancedSalesBot()
    
#     results = []
#     for test in test_cases:
#         print(f"\n🔍 Testing: {test['name']}")
#         print(f"Input: {test['input']}")
        
#         result = bot.enhanced_process_user_input(test['input'])
        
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
#             "response": result['response'][:100] + "..."
#         }
        
#         results.append(test_result)
        
#         print(f"✅ Keyword Score: {keyword_score:.2f}")
#         print(f"✅ Handoff Correct: {handoff_correct}")
#         print(f"📝 Response: {test_result['response']}")
    
#     # Calculate overall scores
#     avg_keyword = sum(r['keyword_score'] for r in results) / len(results)
#     avg_handoff = sum(1 for r in results if r['handoff_correct']) / len(results)
#     overall_score = (avg_keyword + avg_handoff) / 2
    
#     print(f"\n📊 BACKTEST RESULTS:")
#     print(f"Average Keyword Score: {avg_keyword:.2f}")
#     print(f"Handoff Accuracy: {avg_handoff:.2f}")
#     print(f"OVERALL SCORE: {overall_score:.2f}")
    
#     return results, overall_score

# if __name__ == "__main__":
#     results, score = run_backtest_tests()



# backtest_bot.py
"""
Comprehensive backtesting for TechCulture.ai sales bot
"""

from enhanced_sales_bot import EnhancedSalesBot

def run_comprehensive_backtests():
    test_cases = [
        # Service Inquiries
        {
            "name": "General Services Inquiry",
            "input": "What services do you offer?",
            "expected_keywords": ["website", "mobile", "development", "services", "solutions"],
            "should_handoff": False
        },
        {
            "name": "Specific Service - Web Development",
            "input": "Do you do website development?",
            "expected_keywords": ["website", "development", "e-commerce", "custom"],
            "should_handoff": False
        },
        {
            "name": "Specific Service - Mobile Apps",
            "input": "Do you develop mobile apps?",
            "expected_keywords": ["mobile", "apps", "ios", "android", "development"],
            "should_handoff": False
        },
        
        # Pricing Inquiries (Should trigger handoff)
        {
            "name": "General Pricing Inquiry",
            "input": "How much does it cost?",
            "expected_keywords": ["pricing", "specialist", "email", "contact", "quote"],
            "should_handoff": True
        },
        {
            "name": "Specific Service Pricing",
            "input": "How much for a website?",
            "expected_keywords": ["website", "development", "costs", "email", "consultation"],
            "should_handoff": True
        },
        
        # Industry-Specific Inquiries
        {
            "name": "Healthcare Industry Inquiry",
            "input": "Do you have experience in Healthcare?",
            "expected_keywords": ["healthcare", "experience", "solutions", "compliance"],
            "should_handoff": False
        },
        {
            "name": "FinTech Inquiry",
            "input": "We need FinTech software",
            "expected_keywords": ["fintech", "specialization", "specialist", "email"],
            "should_handoff": False
        },
        
        # Portfolio & Case Studies
        {
            "name": "Portfolio Request",
            "input": "Show me your previous work",
            "expected_keywords": ["portfolio", "case studies", "projects", "success"],
            "should_handoff": False
        },
        
        # Contact Information Scenarios
        {
            "name": "Contact Info Provided",
            "input": "My email is john@example.com and phone is 555-0123",
            "expected_keywords": ["thank you", "contact", "specialist", "24 hours"],
            "should_handoff": True
        },
        {
            "name": "Project Initiation",
            "input": "I want to start a project",
            "expected_keywords": ["fantastic", "email", "consultation", "specialist"],
            "should_handoff": False  # Should ask for contact info first
        },
        
        # Out-of-Context Handling
        {
            "name": "Weather Inquiry",
            "input": "What's the weather today?",
            "expected_keywords": ["technology", "services", "business", "project"],
            "should_handoff": False
        },
        {
            "name": "Product Sales Inquiry",
            "input": "I want to buy a laptop",
            "expected_keywords": ["software", "development", "solutions", "business"],
            "should_handoff": False
        },
        
        # Process & Methodology
        {
            "name": "Process Inquiry",
            "input": "How does your process work?",
            "expected_keywords": ["process", "phase", "development", "agile"],
            "should_handoff": False
        }
    ]
    
    print("🧪 COMPREHENSIVE BACKTESTING...")
    print("=" * 60)
    
    bot = EnhancedSalesBot()
    
    results = []
    category_results = {
        "Service Inquiries": [],
        "Pricing Handoffs": [],
        "Industry Specific": [],
        "Contact Collection": [],
        "Out-of-Context": [],
        "Process & Portfolio": []
    }
    
    for test in test_cases:
        print(f"\n🔍 Testing: {test['name']}")
        print(f"   Input: '{test['input']}'")
        
        result = bot.enhanced_process_user_input(test['input'])
        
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
            "response": result['response'][:150] + "...",
            "handoff_actual": result['handoff_triggered']
        }
        
        results.append(test_result)
        
        # Categorize results
        if "service" in test['name'].lower():
            category_results["Service Inquiries"].append(test_result)
        elif "pricing" in test['name'].lower():
            category_results["Pricing Handoffs"].append(test_result)
        elif "industry" in test['name'].lower():
            category_results["Industry Specific"].append(test_result)
        elif "contact" in test['name'].lower() or "email" in test['input'].lower():
            category_results["Contact Collection"].append(test_result)
        elif "weather" in test['name'].lower() or "buy" in test['input'].lower():
            category_results["Out-of-Context"].append(test_result)
        else:
            category_results["Process & Portfolio"].append(test_result)
        
        print(f"   ✅ Keyword Score: {keyword_score:.2f}")
        print(f"   ✅ Handoff Correct: {handoff_correct} (Expected: {test['should_handoff']}, Got: {result['handoff_triggered']})")
        print(f"   📝 Response Preview: {test_result['response']}")
    
    # Calculate overall scores
    print("\n" + "=" * 60)
    print("📊 COMPREHENSIVE BACKTEST RESULTS")
    print("=" * 60)
    
    overall_keyword = sum(r['keyword_score'] for r in results) / len(results)
    overall_handoff = sum(1 for r in results if r['handoff_correct']) / len(results)
    overall_score = (overall_keyword + overall_handoff) / 2
    
    print(f"\n🎯 OVERALL PERFORMANCE:")
    print(f"   Average Keyword Score: {overall_keyword:.2f}/1.00")
    print(f"   Handoff Accuracy: {overall_handoff:.2f}/1.00")
    print(f"   OVERALL SCORE: {overall_score:.2f}/1.00")
    
    # Category breakdown
    print(f"\n📈 CATEGORY BREAKDOWN:")
    for category, category_tests in category_results.items():
        if category_tests:
            cat_keyword = sum(t['keyword_score'] for t in category_tests) / len(category_tests)
            cat_handoff = sum(1 for t in category_tests if t['handoff_correct']) / len(category_tests)
            cat_score = (cat_keyword + cat_handoff) / 2
            print(f"   {category}: {cat_score:.2f} ({len(category_tests)} tests)")
    
    # Detailed analysis
    print(f"\n🔍 DETAILED ANALYSIS:")
    
    # Handoff effectiveness
    correct_handoffs = sum(1 for r in results if r['handoff_correct'])
    total_handoff_decisions = len(results)
    handoff_effectiveness = correct_handoffs / total_handoff_decisions
    
    print(f"   Handoff Decision Accuracy: {handoff_effectiveness:.2f}")
    
    # Contact collection effectiveness
    contact_tests = [r for r in results if "contact" in r['name'].lower() or "email" in [r['name'] for r in results if "email" in r.get('input', '')]]
    if contact_tests:
        contact_score = sum(t['overall_score'] for t in contact_tests) / len(contact_tests)
        print(f"   Contact Collection Score: {contact_score:.2f}")
    
    # Service knowledge effectiveness
    service_tests = [r for r in results if "service" in r['name'].lower()]
    if service_tests:
        service_score = sum(t['keyword_score'] for t in service_tests) / len(service_tests)
        print(f"   Service Knowledge Score: {service_score:.2f}")
    
    print(f"\n💡 RECOMMENDATIONS:")
    if overall_handoff < 0.9:
        print("   • Focus on improving handoff trigger accuracy")
    if overall_keyword < 0.8:
        print("   • Enhance response relevance to user queries")
    if overall_score >= 0.85:
        print("   • Excellent! Model is ready for deployment")
    elif overall_score >= 0.75:
        print("   • Good performance, consider additional fine-tuning")
    else:
        print("   • Needs significant improvement before deployment")
    
    return results, overall_score

if __name__ == "__main__":
    results, score = run_comprehensive_backtests()
    
    # Save results to file
    with open("backtest_results.txt", "w", encoding="utf-8") as f:
        f.write(f"Backtest Results - Overall Score: {score:.2f}\n")
        f.write("=" * 50 + "\n")
        for result in results:
            f.write(f"\nTest: {result['name']}\n")
            f.write(f"Keyword Score: {result['keyword_score']:.2f}\n")
            f.write(f"Handoff Correct: {result['handoff_correct']}\n")
            f.write(f"Overall: {result['overall_score']:.2f}\n")
            f.write(f"Response: {result['response']}\n")
    
    print(f"\n📄 Detailed results saved to: backtest_results.txt")