"""
Practical examples for Domain Reputation System
Demonstrates common use cases and integration patterns
"""
import os
import json
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

from api_wrapper import DomainReputationAPI
from email_system import Email


def example_1_single_domain_analysis():
    """Example 1: Analyze a single domain"""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Single Domain Analysis")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        print("\nAnalyzing domain: gmail.com")
        result = api.analyze_domain("gmail.com")

        print(f"\nResults:")
        print(f"  Domain: {result['domain']}")
        print(f"  Reputation Score: {result['reputation_score']}/100")
        print(f"  Risk Level: {result['risk_level']}")
        print(f"  Summary: {result['analysis_summary']}")
        print(f"  Trust Indicators: {', '.join(result['trust_indicators'][:3])}")
        if result['risk_factors']:
            print(f"  Risk Factors: {', '.join(result['risk_factors'][:3])}")

    except Exception as e:
        print(f"Error: {e}")


def example_2_batch_domain_analysis():
    """Example 2: Analyze multiple domains in batch"""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Batch Domain Analysis")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        domains = ["gmail.com", "microsoft.com", "example.com", "test.local"]
        print(f"\nAnalyzing {len(domains)} domains...")

        results = api.analyze_domains(domains)

        print(f"\nResults:")
        for result in results:
            if "error" not in result:
                print(f"\n  {result['domain']}")
                print(f"    Score: {result['reputation_score']}/100")
                print(f"    Risk: {result['risk_level']}")
            else:
                print(f"\n  {result['domain']}")
                print(f"    Error: {result['error']}")

    except Exception as e:
        print(f"Error: {e}")


def example_3_email_security_analysis():
    """Example 3: Analyze single email for security threats"""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Email Security Analysis")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        print("\nAnalyzing email...")
        result = api.analyze_email(
            sender="user@gmail.com",
            recipient="admin@company.com",
            subject="Urgent: Account Verification Required",
            body="Please verify your account details by clicking the link below...",
        )

        print(f"\nEmail Security Report:")
        print(f"  From: {result['email']['sender']}")
        print(f"  To: {result['email']['recipient']}")
        print(f"  Subject: {result['email']['subject']}")
        print(f"\n  Security Assessment:")
        print(f"    Is Safe: {result['security']['is_safe']}")
        print(f"    Threat Level: {result['security']['threat_level']}")
        print(f"    Confidence: {result['security']['confidence_score']:.2%}")

        if result['security']['flags']:
            print(f"\n  Flags:")
            for flag in result['security']['flags']:
                print(f"    - {flag}")

        if result['security']['recommendations']:
            print(f"\n  Recommendations:")
            for rec in result['security']['recommendations'][:3]:
                print(f"    - {rec}")

    except Exception as e:
        print(f"Error: {e}")


def example_4_batch_email_analysis():
    """Example 4: Analyze multiple emails"""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Batch Email Analysis")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        emails = [
            {
                "sender": "user1@gmail.com",
                "recipient": "admin@company.com",
                "subject": "Monthly Report",
                "body": "Please find the monthly report attached.",
            },
            {
                "sender": "user2@yahoo.com",
                "recipient": "admin@company.com",
                "subject": "Update on Project",
                "body": "Project is on track, will deliver next week.",
            },
            {
                "sender": "support@unknown-domain.com",
                "recipient": "admin@company.com",
                "subject": "Verify Your Account",
                "body": "Click here to verify your account immediately.",
            },
        ]

        print(f"\nAnalyzing {len(emails)} emails...")
        reports = api.analyze_emails(emails)

        print(f"\nAnalysis Summary:")
        safe_count = sum(1 for r in reports if r.get('security', {}).get('is_safe'))
        threat_count = len(reports) - safe_count

        print(f"  Total Emails: {len(reports)}")
        print(f"  Safe Emails: {safe_count}")
        print(f"  Suspicious Emails: {threat_count}")

        print(f"\nDetailed Results:")
        for i, report in enumerate(reports, 1):
            if "error" in report:
                continue
            print(f"\n  Email #{i}")
            print(f"    From: {report['email']['sender']}")
            print(f"    Safe: {report['security']['is_safe']}")
            print(f"    Threat Level: {report['security']['threat_level']}")

    except Exception as e:
        print(f"Error: {e}")


def example_5_filter_emails():
    """Example 5: Filter emails by safety criteria"""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Email Filtering")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        emails = [
            {
                "sender": "user1@gmail.com",
                "recipient": "admin@company.com",
                "subject": "Report",
                "body": "Monthly report",
            },
            {
                "sender": "user2@suspicious.com",
                "recipient": "admin@company.com",
                "subject": "Verify Account",
                "body": "Click to verify",
            },
        ]

        print(f"\nFiltering {len(emails)} emails by safety criteria...")

        # Filter safe emails
        safe_emails = api.filter_safe_emails(emails, min_score=60.0)
        print(f"\nSafe emails (score >= 60): {len(safe_emails)}")

        # Filter suspicious emails
        suspicious_emails = api.filter_suspicious_emails(emails, max_score=40.0)
        print(f"Suspicious emails (score <= 40): {len(suspicious_emails)}")

    except Exception as e:
        print(f"Error: {e}")


def example_6_domain_insights():
    """Example 6: Get detailed domain insights"""
    print("\n" + "=" * 70)
    print("EXAMPLE 6: Domain Insights")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        domain = "gmail.com"
        print(f"\nGetting detailed insights for: {domain}")

        insights = api.get_domain_insights(domain)

        print(f"\nDomain Insights:")
        print(f"  Domain: {insights['domain']}")
        print(f"  Reputation Score: {insights['reputation']['score']}/100")
        print(f"  Risk Level: {insights['reputation']['risk_level']}")
        print(f"  Summary: {insights['reputation']['summary']}")
        print(f"  Action Required: {insights['action_required']}")

        print(f"\n  Trust Indicators:")
        for indicator in insights['indicators']['trust'][:3]:
            print(f"    ✓ {indicator}")

        if insights['indicators']['risk']:
            print(f"\n  Risk Factors:")
            for risk in insights['indicators']['risk'][:3]:
                print(f"    ✗ {risk}")

        if insights['recommendations']:
            print(f"\n  Recommendations:")
            for rec in insights['recommendations'][:2]:
                print(f"    → {rec}")

    except Exception as e:
        print(f"Error: {e}")


def example_7_whitelist_blacklist():
    """Example 7: Check domain whitelists and blacklists"""
    print("\n" + "=" * 70)
    print("EXAMPLE 7: Whitelist/Blacklist Check")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        test_domains = ["gmail.com", "example.com"]

        print(f"\nChecking {len(test_domains)} domains...")

        for domain in test_domains:
            is_whitelisted = api.check_domain_whitelist(domain, whitelist_score=80.0)
            is_blacklisted = api.check_domain_blacklist(domain, blacklist_score=20.0)

            print(f"\n  {domain}")
            print(f"    Whitelisted (score >= 80): {is_whitelisted}")
            print(f"    Blacklisted (score <= 20): {is_blacklisted}")

    except Exception as e:
        print(f"Error: {e}")


def example_8_json_export():
    """Example 8: Export analysis results as JSON"""
    print("\n" + "=" * 70)
    print("EXAMPLE 8: JSON Export")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        print("\nAnalyzing domain and exporting as JSON...")

        result = api.analyze_domain("gmail.com")
        json_str = api.export_analysis_json(result)

        print(f"\nJSON Export:")
        print(json_str[:500] + "..." if len(json_str) > 500 else json_str)

    except Exception as e:
        print(f"Error: {e}")


def example_9_csv_import():
    """Example 9: Import and analyze domains from CSV"""
    print("\n" + "=" * 70)
    print("EXAMPLE 9: CSV Import/Analysis")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        csv_data = """gmail.com
microsoft.com
example.com"""

        print(f"\nAnalyzing domains from CSV...")
        results = api.analyze_csv_domains(csv_data)

        print(f"\nResults:")
        for result in results:
            if "error" not in result:
                print(f"  {result['domain']}: Score {result['reputation_score']}")

    except Exception as e:
        print(f"Error: {e}")


def example_10_email_csv_import():
    """Example 10: Import and analyze emails from CSV"""
    print("\n" + "=" * 70)
    print("EXAMPLE 10: Email CSV Import/Analysis")
    print("=" * 70)

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  GROQ_API_KEY not set")
        return

    api = DomainReputationAPI(groq_api_key=api_key)

    try:
        csv_data = """user1@gmail.com,admin@company.com,Report,Monthly report attached
user2@unknown.com,admin@company.com,Verify Account,Click to verify now"""

        print(f"\nAnalyzing emails from CSV...")
        reports = api.analyze_csv_emails(csv_data)

        print(f"\nResults:")
        for i, report in enumerate(reports, 1):
            if "error" not in report:
                print(f"  Email #{i}: {report['security']['threat_level']}")

    except Exception as e:
        print(f"Error: {e}")


def run_all_examples():
    """Run all examples"""
    print("\n" + "=" * 70)
    print("Domain Reputation System - Practical Examples")
    print("=" * 70)

    examples = [
        example_1_single_domain_analysis,
        example_2_batch_domain_analysis,
        example_3_email_security_analysis,
        example_4_batch_email_analysis,
        example_5_filter_emails,
        example_6_domain_insights,
        example_7_whitelist_blacklist,
        example_8_json_export,
        example_9_csv_import,
        example_10_email_csv_import,
    ]

    for example in examples:
        try:
            example()
        except KeyboardInterrupt:
            print("\n\nExecution interrupted by user")
            break
        except Exception as e:
            print(f"Example error: {e}")

    print("\n" + "=" * 70)
    print("Examples Complete")
    print("=" * 70)


if __name__ == "__main__":
    run_all_examples()
