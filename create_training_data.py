# create_massive_training_data.py
"""
Create massive training data (10,000+ samples) for TechCulture.ai
"""

import random
import json
from typing import List, Dict

class MassiveTrainingDataGenerator:
    def __init__(self):
        self.services = [
            "Website Design & Development", "E-Commerce Development", "CMS Development",
            "CRM, LMS, ERP Development", "Custom Web Application Development", 
            "Mobile App Development (iOS & Android)", "API Development & Integration",
            "Software Testing & QA", "Website Maintenance & Support", 
            "SEO & Digital Marketing Services", "Security Audits & Compliance",
            "Cloud Security & Data Protection", "Artificial Intelligence (AI & ML) Solutions",
            "Chatbot & Virtual Assistant Development", "Big Data Management",
            "IT Strategy & Roadmap Consulting", "Digital Transformation Services"
        ]
        
        self.industries = [
            "FinTech & Banking", "Healthcare & Telemedicine", "Retail & E-Commerce",
            "Education & E-Learning", "Real Estate & Property Tech", "Travel & Logistics",
            "Manufacturing & Industrial", "Insurance Technology", "LegalTech",
            "Government & Public Sector", "Defense & Aerospace", "Pharmaceutical",
            "Construction & Engineering", "Sports & Fitness", "Non-Profit & NGO",
            "Event Management", "Supply Chain", "Fashion & Lifestyle", "Gaming & Esports",
            "Cybersecurity", "Food & Beverage", "Smart Cities & IoT", "HRTech"
        ]
        
        self.tech_keywords = [
            "React", "Next.js", "Vue.js", "Node.js", "Python", "Django", "Laravel",
            "WordPress", "Swift", "Kotlin", "Flutter", "React Native", "AWS",
            "Google Cloud", "Azure", "MySQL", "PostgreSQL", "MongoDB", "Docker",
            "Kubernetes", "TensorFlow", "PyTorch", "Machine Learning", "AI"
        ]

    def generate_service_queries(self, count: int = 2000) -> List[Dict]:
        """Generate service-related queries"""
        samples = []
        
        service_templates = [
            ("What services do you offer?", "services_general"),
            ("What do you do?", "services_general"), 
            ("Tell me about your services", "services_general"),
            ("What can you help with?", "services_general"),
            ("What technology services do you provide?", "services_general"),
            ("What are your capabilities?", "services_general"),
            ("What solutions do you offer?", "services_general"),
            ("Do you offer {service}?", "service_specific"),
            ("We need {service}", "service_specific"),
            ("Looking for {service} company", "service_specific"),
            ("Can you do {service}?", "service_specific"),
            ("Do you provide {service}?", "service_specific"),
            ("I want {service}", "service_specific"),
            ("Need help with {service}", "service_specific"),
            ("{service} development", "service_specific"),
            ("Build {service}", "service_specific"),
            ("Create {service}", "service_specific"),
            ("Develop {service}", "service_specific"),
            ("Make {service}", "service_specific")
        ]
        
        for _ in range(count):
            template, query_type = random.choice(service_templates)
            
            if "{service}" in template:
                service = random.choice(self.services)
                input_text = template.format(service=service)
                
                if query_type == "service_specific":
                    output = self._generate_service_specific_response(service)
                else:
                    output = self._generate_services_general_response()
            else:
                input_text = template
                output = self._generate_services_general_response()
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "services",
                "handoff": False
            })
        
        return samples

    def generate_pricing_queries(self, count: int = 1500) -> List[Dict]:
        """Generate pricing queries (handoff triggers)"""
        samples = []
        
        pricing_templates = [
            ("How much does it cost?", "general"),
            ("What's your pricing?", "general"),
            ("How much for a website?", "website"),
            ("What do you charge?", "general"),
            ("What are your rates?", "general"), 
            ("How much will it cost?", "general"),
            ("What's the price?", "general"),
            ("Can you give me a quote?", "quote"),
            ("I need pricing for {service}", "service"),
            ("How much for {service}?", "service"),
            ("What's the cost of {service}?", "service"),
            ("Price for {service}", "service"),
            ("Budget for {service}", "service"),
            ("How much to build {service}?", "service"),
            ("Cost estimate for {service}", "service"),
            ("What's your hourly rate?", "hourly"),
            ("Do you have packages?", "packages"),
            ("What's included in your pricing?", "included"),
            ("Can I see your price list?", "list"),
            ("How do you charge?", "method")
        ]
        
        for _ in range(count):
            template, price_type = random.choice(pricing_templates)
            
            if "{service}" in template:
                service = random.choice(self.services)
                input_text = template.format(service=service)
            else:
                input_text = template
            
            output = self._generate_pricing_response(price_type, service if "{service}" in template else None)
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "pricing",
                "handoff": True
            })
        
        return samples

    def generate_industry_queries(self, count: int = 2000) -> List[Dict]:
        """Generate industry-specific queries"""
        samples = []
        
        industry_templates = [
            ("Do you work with {industry} companies?", "experience"),
            ("Have you done {industry} projects?", "experience"),
            ("We need {industry} software", "need"),
            ("Are you experienced in {industry}?", "experience"),
            ("Can you build {industry} solutions?", "capability"),
            ("Do you have {industry} experience?", "experience"),
            ("Looking for {industry} developer", "search"),
            ("Need {industry} app", "need"),
            ("{industry} platform development", "development"),
            ("Build {industry} system", "development"),
            ("Create {industry} software", "development"),
            ("Develop {industry} solution", "development"),
            ("{industry} technology partner", "partner"),
            ("{industry} digital transformation", "transformation"),
            ("{industry} mobile app", "mobile"),
            ("{industry} web application", "web"),
            ("{industry} CRM system", "crm"),
            ("{industry} e-commerce", "ecommerce"),
            ("{industry} LMS platform", "lms"),
            ("{industry} analytics", "analytics")
        ]
        
        for _ in range(count):
            template, industry_type = random.choice(industry_templates)
            industry = random.choice(self.industries)
            input_text = template.format(industry=industry)
            
            output = self._generate_industry_response(industry, industry_type)
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "industry",
                "handoff": False
            })
        
        return samples

    def generate_technology_queries(self, count: int = 1000) -> List[Dict]:
        """Generate technology-specific queries"""
        samples = []
        
        tech_templates = [
            ("What technologies do you use?", "general"),
            ("What's your tech stack?", "stack"),
            ("Do you use {tech}?", "specific"),
            ("What programming languages?", "languages"),
            ("Which frameworks do you use?", "frameworks"),
            ("Do you work with {tech}?", "specific"),
            ("{tech} development", "development"),
            ("Are you experienced with {tech}?", "experience"),
            ("Can you build with {tech}?", "capability"),
            ("What databases do you use?", "databases"),
            ("Cloud platforms?", "cloud"),
            ("Mobile technologies?", "mobile"),
            ("AI/ML technologies?", "ai_ml"),
            ("What CMS platforms?", "cms"),
            ("E-commerce platforms?", "ecommerce"),
            ("Do you use {tech} for {service}?", "service_tech")
        ]
        
        for _ in range(count):
            template, tech_type = random.choice(tech_templates)
            
            if "{tech}" in template and "{service}" in template:
                tech = random.choice(self.tech_keywords)
                service = random.choice(self.services)
                input_text = template.format(tech=tech, service=service)
            elif "{tech}" in template:
                tech = random.choice(self.tech_keywords)
                input_text = template.format(tech=tech)
            else:
                input_text = template
            
            output = self._generate_tech_response(tech_type)
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "technology",
                "handoff": False
            })
        
        return samples

    def generate_portfolio_queries(self, count: int = 800) -> List[Dict]:
        """Generate portfolio and case study queries"""
        samples = []
        
        portfolio_templates = [
            ("Do you have examples of your work?", "examples"),
            ("Show me your previous projects", "projects"),
            ("Can I see your portfolio?", "portfolio"),
            ("What projects have you done?", "projects"),
            ("Do you have case studies?", "case_studies"),
            ("Show me your success stories", "success"),
            ("What companies have you worked with?", "clients"),
            ("Can you share some work samples?", "samples"),
            ("What's in your portfolio?", "portfolio"),
            ("Previous work examples", "examples"),
            ("Client projects", "projects"),
            ("Success stories", "success"),
            ("Case studies", "case_studies"),
            ("Work portfolio", "portfolio"),
            ("Project examples", "examples")
        ]
        
        for _ in range(count):
            template, portfolio_type = random.choice(portfolio_templates)
            input_text = template
            
            output = self._generate_portfolio_response(portfolio_type)
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "portfolio",
                "handoff": False
            })
        
        return samples

    def generate_process_queries(self, count: int = 800) -> List[Dict]:
        """Generate process and methodology queries"""
        samples = []
        
        process_templates = [
            ("How does your process work?", "general"),
            ("What's your development methodology?", "methodology"),
            ("How do you approach projects?", "approach"),
            ("What's your workflow?", "workflow"),
            ("Can you explain your process?", "explain"),
            ("How do you manage projects?", "management"),
            ("What's your development process?", "development"),
            ("Project timeline?", "timeline"),
            ("How long does it take?", "duration"),
            ("What are the steps?", "steps"),
            ("Development phases?", "phases"),
            ("Project methodology?", "methodology"),
            ("Agile development?", "agile"),
            ("How do you start projects?", "start"),
            ("Project lifecycle?", "lifecycle")
        ]
        
        for _ in range(count):
            template, process_type = random.choice(process_templates)
            input_text = template
            
            output = self._generate_process_response(process_type)
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "process",
                "handoff": False
            })
        
        return samples

    def generate_contact_queries(self, count: int = 1000) -> List[Dict]:
        """Generate contact and initiation queries"""
        samples = []
        
        contact_templates = [
            ("I want to start a project", "start"),
            ("We're ready to begin", "begin"),
            ("Let's get started", "start"),
            ("I need to contact you", "contact"),
            ("How can we get started?", "how_start"),
            ("I want to work with you", "work"),
            ("Let's work together", "together"),
            ("I need your services", "need"),
            ("Want to hire you", "hire"),
            ("Start development", "development"),
            ("Begin project", "project"),
            ("Contact sales", "sales"),
            ("Get in touch", "touch"),
            ("Schedule meeting", "meeting"),
            ("Free consultation", "consultation")
        ]
        
        for _ in range(count):
            template, contact_type = random.choice(contact_templates)
            input_text = template
            
            output = self._generate_contact_response(contact_type)
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "contact",
                "handoff": False
            })
        
        return samples

    def generate_out_of_context_queries(self, count: int = 900) -> List[Dict]:
        """Generate out-of-context queries (handoff or redirection)"""
        samples = []
        
        ooc_queries = [
            ("What's the weather today?", "weather"),
            ("Tell me a joke", "joke"),
            ("How do I fix my computer?", "tech_support"),
            ("I want to buy a laptop", "product_sales"),
            ("What's the best smartphone?", "product_advice"),
            ("How to cook pasta?", "cooking"),
            ("What movies are playing?", "entertainment"),
            ("Sports scores", "sports"),
            ("News today", "news"),
            ("Health advice", "health"),
            ("Legal help", "legal"),
            ("Financial advice", "finance"),
            ("Travel recommendations", "travel"),
            ("Product reviews", "reviews"),
            ("Job openings", "careers")
        ]
        
        for _ in range(count):
            query, ooc_type = random.choice(ooc_queries)
            input_text = query
            
            output = self._generate_ooc_response(ooc_type)
            
            samples.append({
                "input": input_text,
                "output": output,
                "category": "out_of_context",
                "handoff": True  # Handoff for out-of-context
            })
        
        return samples

    def _generate_services_general_response(self) -> str:
        """Generate general services response"""
        return f"""At TechCulture.ai, we provide comprehensive technology solutions across 30+ industries:

🎯 **Core Development Services:**
• Website Design & Development - Custom, responsive websites
• E-Commerce Development - Complete online store solutions  
• Mobile App Development (iOS & Android) - Native and cross-platform
• Custom Web Application Development - Tailored business solutions
• CRM, LMS, ERP Development - Business management systems

📈 **Digital Growth Services:**
• SEO & Digital Marketing Services - Organic growth strategies
• Software Testing & QA - Quality assurance
• Security Audits & Compliance - Security assessment

🤖 **Advanced Solutions:**
• AI & Machine Learning Solutions - Intelligent applications
• Chatbot Development - AI-powered assistants
• Big Data Management - Data processing and analytics
• Cloud Security & Data Protection - Secure cloud infrastructure

We've delivered 1000+ projects for 500+ clients since 2020 with 95% satisfaction. Which service interests you most?"""

    def _generate_service_specific_response(self, service: str) -> str:
        """Generate service-specific response"""
        return f"""**{service}** 🚀

We have extensive experience in {service.lower()}. Our approach includes:

• Customized solutions tailored to your business needs
• Modern technology stack for optimal performance
• Agile development methodology
• Quality assurance and testing
• Ongoing support and maintenance

**Key Benefits:**
- Improved efficiency and productivity
- Enhanced customer experience  
- Scalable architecture for growth
- Competitive advantage in your market

We recently completed a {service.lower()} project that delivered exceptional results for our client. Would you like to discuss your specific requirements?"""

    def _generate_pricing_response(self, price_type: str, service: str = None) -> str:
        """Generate pricing response (always handoff)"""
        if service:
            return f"I understand you need pricing information for {service}. Since every project is unique, I'd like to connect you with our pricing specialist who can provide an accurate quote based on your specific requirements.\n\nThey'll discuss your needs and provide a customized proposal. Could you share your email address so our specialist can contact you within 24 hours?"
        else:
            return f"Thanks for your interest in pricing! Our projects are custom-quoted based on specific requirements to ensure you get exactly what you need.\n\nI'll connect you with our pricing specialist who can provide a detailed quote after understanding your project scope, timeline, and specific features needed. Please share your email address for personalized pricing information."

    def _generate_industry_response(self, industry: str, industry_type: str) -> str:
        """Generate industry-specific response"""
        return f"""**{industry} Solutions** 🏢

Yes, we have extensive experience in the {industry.lower()} sector! We've developed specialized solutions including:

• Industry-specific compliance features
• Custom workflow automation
• Secure data handling systems
• Integration with existing platforms
• Scalable architecture for business growth

**Our {industry} Expertise:**
- Deep understanding of industry challenges
- Regulatory compliance knowledge
- Best practices implementation
- Proven success metrics

We've helped multiple {industry.lower()} clients achieve significant improvements in efficiency and customer satisfaction. What specific challenges are you facing in your {industry.lower()} operations?"""

    def _generate_tech_response(self, tech_type: str) -> str:
        """Generate technology response"""
        return f"""**Our Technology Stack** 💻

We use modern, proven technologies tailored to each project:

**Web Development:**
• Frontend: React, Next.js, Vue.js, TypeScript
• Backend: Node.js, Python Django, PHP Laravel, .NET Core
• CMS: WordPress, Contentful, Strapi, Custom CMS

**Mobile Development:**
• Native iOS: Swift, SwiftUI
• Native Android: Kotlin, Java  
• Cross-platform: React Native, Flutter

**Database & Cloud:**
• Databases: MySQL, PostgreSQL, MongoDB, Redis
• Cloud: AWS, Google Cloud, Azure
• DevOps: Docker, Kubernetes, CI/CD

**AI & Advanced:**
• Machine Learning: TensorFlow, PyTorch
• NLP: spaCy, Transformer models
• Computer Vision: OpenCV

We choose technologies based on performance, scalability, security, and your specific business needs. Which technology stack interests you?"""

    def _generate_portfolio_response(self, portfolio_type: str) -> str:
        """Generate portfolio response"""
        return f"""**Our Portfolio & Success Stories** 📊

You can explore our complete portfolio at: https://techculture.ai/portfolio

**Recent Success Stories:**

🏥 **Healthcare Platform** - Built telemedicine solution serving 50,000+ patients
🛒 **E-Commerce Empire** - Custom online store generating $2M+ annual revenue  
📱 **Fitness App** - Mobile app with 250,000+ downloads and 4.9-star rating
💼 **Enterprise CRM** - Custom system reducing sales cycle by 35%
🏦 **FinTech Solution** - Banking platform processing $10M+ transactions

**Industry Experience:**
We've delivered projects across 30+ industries including Healthcare, FinTech, Retail, Education, and more.

I can have our team send specific case studies relevant to your industry. What's your business domain?"""

    def _generate_process_response(self, process_type: str) -> str:
        """Generate process response"""
        return f"""**Our Proven Development Process** 🔄

We follow a structured 5-phase approach:

1. **Discovery & Strategy** - Deep requirement analysis and planning
2. **Design & Planning** - UX/UI design and technical architecture  
3. **Development & Testing** - Agile development with continuous QA
4. **Deployment & Launch** - Smooth production deployment
5. **Support & Optimization** - Ongoing maintenance and improvements

**Key Features:**
• Agile methodology with 2-week sprints
• Regular client demos and feedback
• Transparent communication
• Quality assurance at every stage
• 95% on-time delivery rate

This process ensures we deliver high-quality solutions that meet your business objectives. Ready to start your project?"""

    def _generate_contact_response(self, contact_type: str) -> str:
        """Generate contact response"""
        return f"""That's fantastic! 🎉 I'm excited to help you get started.

To connect you with the right specialist and schedule our initial consultation, please share:

• Your name
• Email address  
• Phone number (optional)
• Brief project description

**What happens next:**
1. Our specialist will contact you within 24 hours
2. Free discovery session to understand your requirements
3. Customized project proposal with timeline
4. Project kickoff once approved

What's the best way to contact you?"""

    def _generate_ooc_response(self, ooc_type: str) -> str:
        """Generate out-of-context response (handoff)"""
        return f"I understand your question, but I specialize in technology services at TechCulture.ai. 🛠️\n\nWe provide custom software development, websites, mobile apps, and digital solutions for businesses. If you need help with technology projects or digital transformation, I'd be excited to assist you!\n\nLet me connect you with a human agent who can better address your query. Please share your contact information and they'll reach out shortly."

    def generate_massive_training_data(self, total_samples: int = 10000) -> List[Dict]:
        """Generate massive training dataset"""
        print(f"🚀 Generating {total_samples} training samples...")
        
        # Calculate distribution
        distribution = {
            'services': 0.20,      # 2000
            'pricing': 0.15,       # 1500  
            'industry': 0.20,      # 2000
            'technology': 0.10,    # 1000
            'portfolio': 0.08,     # 800
            'process': 0.08,       # 800
            'contact': 0.10,       # 1000
            'out_of_context': 0.09 # 900
        }
        
        all_samples = []
        
        # Generate each category
        all_samples.extend(self.generate_service_queries(int(total_samples * distribution['services'])))
        all_samples.extend(self.generate_pricing_queries(int(total_samples * distribution['pricing'])))
        all_samples.extend(self.generate_industry_queries(int(total_samples * distribution['industry'])))
        all_samples.extend(self.generate_technology_queries(int(total_samples * distribution['technology'])))
        all_samples.extend(self.generate_portfolio_queries(int(total_samples * distribution['portfolio'])))
        all_samples.extend(self.generate_process_queries(int(total_samples * distribution['process'])))
        all_samples.extend(self.generate_contact_queries(int(total_samples * distribution['contact'])))
        all_samples.extend(self.generate_out_of_context_queries(int(total_samples * distribution['out_of_context'])))
        
        # Shuffle samples
        random.shuffle(all_samples)
        
        print(f"✅ Generated {len(all_samples)} training samples")
        
        # Print category breakdown
        categories = {}
        for sample in all_samples:
            cat = sample['category']
            categories[cat] = categories.get(cat, 0) + 1
        
        print("\n📊 Category Breakdown:")
        for cat, count in categories.items():
            print(f"   {cat}: {count} samples")
        
        return all_samples

    def save_training_data(self, samples: List[Dict], filename: str = "gpt2_massive_training_data.txt"):
        """Save training data in GPT-2 format"""
        training_texts = []
        
        for sample in samples:
            training_text = f"Customer: {sample['input']}\nAssistant: {sample['output']}<|endoftext|>"
            training_texts.append(training_text)
        
        with open(filename, "w", encoding="utf-8") as f:
            for text in training_texts:
                f.write(text + "\n")
        
        print(f"💾 Saved {len(training_texts)} samples to {filename}")
        
        # Also save as JSON for analysis
        json_filename = filename.replace(".txt", ".json")
        with open(json_filename, "w", encoding="utf-8") as f:
            json.dump(samples, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Saved JSON version to {json_filename}")

def main():
    generator = MassiveTrainingDataGenerator()
    
    # Generate 10,000 samples
    training_samples = generator.generate_massive_training_data(10000)
    
    # Save training data
    generator.save_training_data(training_samples)
    
    print(f"\n🎉 Massive training data generation completed!")
    print(f"📁 Files created:")
    print(f"   - gpt2_massive_training_data.txt (GPT-2 format)")
    print(f"   - gpt2_massive_training_data.json (Analysis format)")

if __name__ == "__main__":
    main()