"""
Main application - Domain Reputation Email System
"""
import os
import sys
import json
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from domain_reputation_model import GroqDomainReputationModel
from email_system import EmailReputationSystem, Email


def main():
    """Main application entry point"""

    # Get API key
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY environment variable not set")
        print("Please create a .env file with: GROQ_API_KEY=your_api_key")
        return

    print("=" * 70)
    print("Domain Reputation Email Security System")
    print("Powered by Groq LLM API")
    print("=" * 70)

    # Initialize system
    email_system = EmailReputationSystem(groq_api_key=api_key)

    # Example 1: Analyze single domain
    print("\n[1] Analyzing Single Domain")
    print("-" * 70)
    try:
        domain_model = GroqDomainReputationModel(api_key=api_key)
        analysis = domain_model.analyze_domain("gmail.com")
        print(f"Domain: {analysis.domain}")
        print(f"Reputation Score: {analysis.reputation_score}/100")
        print(f"Risk Level: {analysis.risk_level}")
        print(f"Summary: {analysis.analysis_summary}")
        print(f"Trust Indicators: {', '.join(analysis.trust_indicators)}")
        print(f"Risk Factors: {', '.join(analysis.risk_factors)}")
    except Exception as e:
        print(f"Error: {e}")

    # Example 2: Analyze email
    print("\n[2] Analyzing Email")
    print("-" * 70)
    try:
        # Create sample email
        sample_email = Email(
            sender="user@gmail.com",
            recipient="recipient@company.com",
            subject="Important Information",
            body="Please verify your account details...",
        )

        report = email_system.analyze_email(sample_email)
        print(f"Email from: {report.email.sender}")
        print(f"Email to: {report.email.recipient}")
        print(f"Subject: {report.email.subject}")
        print(f"Is Safe: {report.is_safe}")
        print(f"Threat Level: {report.threat_level}")
        print(f"Confidence Score: {report.confidence_score:.2%}")
        print(f"Flags: {report.flags if report.flags else 'None'}")
        print(f"Recommendations: {report.recommendations}")

    except Exception as e:
        print(f"Error: {e}")

    # Example 3: Batch analysis
    print("\n[3] Batch Email Analysis")
    print("-" * 70)
    try:
        emails = [
            Email(
                sender="user1@gmail.com",
                recipient="admin@company.com",
                subject="Meeting Update",
                body="Updated meeting schedule",
            ),
            Email(
                sender="user2@yahoo.com",
                recipient="admin@company.com",
                subject="File Sharing",
                body="Share important files",
            ),
        ]

        reports = email_system.batch_analyze_emails(emails)
        summary = email_system.get_summary_report(reports)

        print(f"Total Emails Analyzed: {summary['total_emails_analyzed']}")
        print(f"Safe Emails: {summary['safe_emails']}")
        print(f"Percentage Safe: {summary['percentage_safe']:.1f}%")
        print(f"Critical Threats: {summary['critical_threat_emails']}")
        print(f"High Threats: {summary['high_threat_emails']}")
        print(f"Average Confidence: {summary['average_confidence']:.2%}")

    except Exception as e:
        print(f"Error: {e}")

    # Example 4: Risk Assessment
    print("\n[4] Quick Risk Assessment")
    print("-" * 70)
    try:
        domain_model = GroqDomainReputationModel(api_key=api_key)
        risk = domain_model.get_risk_assessment("example.com")
        print(f"Domain: {risk['domain']}")
        print(f"Safe: {risk['safe']}")
        print(f"Suspicious: {risk['suspicious']}")
        print(f"Score: {risk['score']}/100")
        print(f"Risk Level: {risk['risk_level']}")
        print(f"Recommended Action: {risk['action']}")
    except Exception as e:
        print(f"Error: {e}")

    print("\n" + "=" * 70)
    print("Analysis Complete")
    print("=" * 70)


if __name__ == "__main__":
    main()
