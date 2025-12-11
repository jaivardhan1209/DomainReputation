# 🌐 Domain Reputation Email System

[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status: Production Ready](https://img.shields.io/badge/Status-Production%20Ready-green.svg)]()
[![Groq API](https://img.shields.io/badge/Powered%20by-Groq%20API-orange.svg)](https://groq.com)

> **Advanced LLM-powered domain reputation analysis system for email security using Groq API**

A sophisticated, production-ready system that analyzes email domains in real-time using advanced AI to assess trustworthiness and identify security threats. Perfect for email security, phishing detection, and domain reputation monitoring.

---

## ✨ Features

### Core Capabilities
- ✅ **LLM-Based Analysis**: Uses Groq's Mixtral-8x7b model for intelligent domain analysis
- ✅ **Domain Reputation Scoring**: Rate domains 0-100 for trustworthiness
- ✅ **Email Security Analysis**: Detect phishing, spoofing, and malicious emails
- ✅ **Batch Processing**: Analyze multiple emails efficiently
- ✅ **Smart Caching**: Automatic result caching for repeated domains
- ✅ **High-Level API**: Easy-to-use wrapper for quick integration
- ✅ **Multiple Integration Patterns**: 8+ ways to integrate into your system

### Analysis Capabilities
- 🔍 **Domain Trust Assessment**: Analyzes SSL certificates, WHOIS data, domain age
- 📧 **Email Threat Detection**: Evaluates sender/recipient domains for threats
- 🚨 **Risk Scoring**: Calculates confidence scores and threat levels
- 💡 **Smart Recommendations**: Provides actionable security recommendations
- 📊 **Detailed Reports**: Comprehensive analysis with trust indicators and risk factors
- 🛡️ **Security Flags**: Identifies specific threat patterns

---

## 🚀 Quick Start

### 1. Installation (2 minutes)

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/DomainReputation.git
cd DomainReputation

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Key (1 minute)

```bash
# Copy environment template
cp .env.example .env

# Edit .env file and add your Groq API key
nano .env
```

**Get your free Groq API key:**
1. Visit [https://console.groq.com/keys](https://console.groq.com/keys)
2. Sign up (free account)
3. Generate API key
4. Add to `.env`: `GROQ_API_KEY=your_key_here`

### 3. Run Examples (1 minute)

```bash
# Activate virtual environment
source venv/bin/activate

# Run demo
python main.py

# Run comprehensive examples
python examples.py
```

---

## 📖 Usage

### Basic Domain Analysis

```python
from api_wrapper import DomainReputationAPI

# Initialize API
api = DomainReputationAPI(groq_api_key="your_api_key")

# Analyze a domain
result = api.analyze_domain("gmail.com")

print(f"Domain: {result['domain']}")
print(f"Score: {result['reputation_score']}/100")
print(f"Risk Level: {result['risk_level']}")
print(f"Summary: {result['analysis_summary']}")
```

### Email Security Analysis

```python
# Analyze email for threats
report = api.analyze_email(
    sender="user@gmail.com",
    recipient="admin@company.com",
    subject="Important Document",
    body="Please review the attached file..."
)

print(f"From: {report['email']['sender']}")
print(f"Safe: {report['security']['is_safe']}")
print(f"Threat Level: {report['security']['threat_level']}")
print(f"Confidence: {report['security']['confidence_score']:.2%}")
```

### Batch Email Analysis

```python
emails = [
    {
        "sender": "user1@gmail.com",
        "recipient": "admin@company.com",
        "subject": "Report",
        "body": "Monthly report attached"
    },
    {
        "sender": "user2@suspicious.com",
        "recipient": "admin@company.com",
        "subject": "Verify Account",
        "body": "Click to verify your account"
    }
]

# Analyze all emails
reports = api.analyze_emails(emails)

# Get summary
for report in reports:
    print(f"{report['email']['sender']}: {report['security']['threat_level']}")
```

### Filter Safe/Suspicious Emails

```python
# Get only safe emails
safe_emails = api.filter_safe_emails(emails, min_score=60.0)
print(f"Safe emails: {len(safe_emails)}")

# Get suspicious emails
suspicious = api.filter_suspicious_emails(emails, max_score=40.0)
print(f"Suspicious emails: {len(suspicious)}")
```

### Export Results

```python
# Analyze domain
result = api.analyze_domain("example.com")

# Export as JSON
json_result = api.export_analysis_json(result)
print(json_result)

# Import and analyze from CSV
csv_data = """gmail.com
microsoft.com
example.com"""

results = api.analyze_csv_domains(csv_data)
```

---
