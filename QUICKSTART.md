# Quick Start Guide - Domain Reputation Email System

## 5-Minute Setup

### Step 1: Get Groq API Key
1. Go to https://console.groq.com/keys
2. Create a new account or login
3. Generate an API key
4. Copy the key

### Step 2: Configure Environment
```bash
cd /home/jai/DomainReputation

# Create .env file
cp .env.example .env

# Edit .env and add your API key
nano .env
# or
vi .env
```

Add your API key:
```
GROQ_API_KEY=your_api_key_here
```

### Step 3: Install Dependencies
```bash
# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

## Quick Examples

### Analyze a Domain
```python
from domain_reputation_model import GroqDomainReputationModel
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

model = GroqDomainReputationModel(api_key=api_key)
analysis = model.analyze_domain("gmail.com")

print(f"Domain: {analysis.domain}")
print(f"Score: {analysis.reputation_score}/100")
print(f"Risk: {analysis.risk_level}")
```

### Analyze an Email
```python
from email_system import EmailReputationSystem, Email
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

email_system = EmailReputationSystem(groq_api_key=api_key)

email = Email(
    sender="user@gmail.com",
    recipient="admin@company.com",
    subject="Important Update",
    body="Please review this document"
)

report = email_system.analyze_email(email)
print(f"Safe: {report.is_safe}")
print(f"Threat Level: {report.threat_level}")
print(f"Confidence: {report.confidence_score:.2%}")
```

### Use the API Wrapper (Recommended)
```python
from api_wrapper import DomainReputationAPI
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

api = DomainReputationAPI(groq_api_key=api_key)

# Analyze domain
result = api.analyze_domain("example.com")
print(f"Score: {result['reputation_score']}")

# Analyze email
report = api.analyze_email(
    sender="user@gmail.com",
    recipient="admin@company.com",
    subject="Test",
    body="Test email"
)
print(f"Safe: {report['security']['is_safe']}")

# Get domain insights
insights = api.get_domain_insights("example.com")
print(f"Action Required: {insights['action_required']}")
```

## Running Examples

```bash
# Run main application
python main.py

# Run test suite
python test_reputation_system.py

# Run all practical examples
python examples.py
```

## Common Tasks

### Filtering Safe Emails
```python
api = DomainReputationAPI(groq_api_key=api_key)

emails = [
    {"sender": "user@gmail.com", "recipient": "admin@co.com", "subject": "Report", "body": "..."},
    {"sender": "user@unknown.com", "recipient": "admin@co.com", "subject": "Verify", "body": "..."},
]

safe = api.filter_safe_emails(emails, min_score=60)
suspicious = api.filter_suspicious_emails(emails, max_score=40)

print(f"Safe: {len(safe)}, Suspicious: {len(suspicious)}")
```

### Batch Analysis
```python
# Multiple domains
domains = ["gmail.com", "yahoo.com", "outlook.com"]
results = api.analyze_domains(domains)

# Multiple emails
reports = api.analyze_emails(emails)
summary = api.get_email_summary(reports)
```

### Whitelist/Blacklist
```python
# Check if domain is safe
is_safe = api.check_domain_whitelist("gmail.com", whitelist_score=80)

# Check if domain is malicious
is_malicious = api.check_domain_blacklist("spam.com", blacklist_score=20)
```

### Export Results
```python
result = api.analyze_domain("example.com")
json_str = api.export_analysis_json(result)

print(json_str)
```

## Troubleshooting

### "GROQ_API_KEY environment variable not set"
- Make sure .env file exists
- Verify the API key is correct
- Run `cat .env` to check

### "Failed to parse LLM response as JSON"
- This is rare; usually indicates API connectivity issue
- Check internet connection
- Verify API key is valid

### "Rate limit exceeded"
- Groq has usage limits
- Results are cached, so repeated domains won't use more quota
- Wait a moment before retrying

### Import errors
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

## Next Steps

1. **Integrate with your email system**: Use `EmailReputationSystem` class
2. **Set up caching**: Configure cache expiry for repeated domains
3. **Monitor results**: Track reputation scores over time
4. **Adjust thresholds**: Customize safe/suspicious score thresholds
5. **Extend analysis**: Add custom rules for your use case

## File Structure

```
DomainReputation/
├── domain_reputation_model.py    # Core LLM model
├── email_system.py               # Email analysis system
├── api_wrapper.py                # High-level API
├── main.py                       # Example application
├── config.py                     # Configuration
├── requirements.txt              # Python dependencies
├── README.md                     # Full documentation
└── QUICKSTART.md                 # This file
```

## API Reference Summary

### DomainReputationAPI

**Domain Analysis:**
- `analyze_domain(domain)` - Analyze single domain
- `analyze_domains(domains)` - Analyze multiple domains
- `get_risk_level(domain)` - Quick risk assessment
- `get_domain_insights(domain)` - Detailed insights

**Email Analysis:**
- `analyze_email(sender, recipient, subject, body)` - Analyze single email
- `analyze_emails(emails)` - Analyze multiple emails
- `get_email_summary(reports)` - Summary statistics

**Filtering:**
- `filter_safe_emails(emails, min_score)` - Get safe emails
- `filter_suspicious_emails(emails, max_score)` - Get suspicious emails
- `get_critical_threats(reports)` - Get critical threats

**Utility:**
- `check_domain_whitelist(domain)` - Check if whitelisted
- `check_domain_blacklist(domain)` - Check if blacklisted

**Export:**
- `export_analysis_json(analysis)` - Export as JSON
- `export_report_json(report)` - Export report as JSON

## Support & Resources

- **Groq Console**: https://console.groq.com
- **API Documentation**: https://console.groq.com/docs
- **GitHub**: Check for updates and examples

## Tips & Tricks

1. **Cache Results**: Analyzed domains are cached automatically
2. **Batch Processing**: Analyze multiple items at once for efficiency
3. **Thresholds**: Customize reputation thresholds for your use case
4. **JSON Export**: Easy integration with logging/monitoring systems
5. **CSV Import**: Load domains/emails from CSV files for batch analysis

