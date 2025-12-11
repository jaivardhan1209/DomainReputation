"""
Advanced API wrapper for Domain Reputation System
Provides RESTful-like interface for integration
"""
from typing import List, Dict, Any, Optional
from dataclasses import asdict
from datetime import datetime
import json

from domain_reputation_model import (
    GroqDomainReputationModel,
    ReputationAnalysis,
)
from email_system import EmailReputationSystem, Email, EmailSecurityReport


class DomainReputationAPI:
    """
    High-level API for domain reputation analysis
    Simplifies integration and provides common operations
    """

    def __init__(self, groq_api_key: str):
        """
        Initialize the reputation API

        Args:
            groq_api_key: Groq API key for LLM analysis
        """
        self.reputation_model = GroqDomainReputationModel(api_key=groq_api_key)
        self.email_system = EmailReputationSystem(groq_api_key=groq_api_key)

    # ==================== Domain Analysis ====================

    def analyze_domain(self, domain: str) -> Dict[str, Any]:
        """
        Analyze a single domain

        Args:
            domain: Domain to analyze

        Returns:
            Dictionary with analysis results
        """
        analysis = self.reputation_model.analyze_domain(domain)
        return self._analysis_to_dict(analysis)

    def analyze_domains(self, domains: List[str]) -> List[Dict[str, Any]]:
        """
        Analyze multiple domains

        Args:
            domains: List of domains to analyze

        Returns:
            List of analysis results
        """
        results = []
        for domain in domains:
            try:
                analysis = self.reputation_model.analyze_domain(domain)
                results.append(self._analysis_to_dict(analysis))
            except Exception as e:
                results.append({
                    "domain": domain,
                    "error": str(e),
                    "status": "failed"
                })
        return results

    def get_risk_level(self, domain: str) -> Dict[str, Any]:
        """
        Get quick risk assessment for a domain

        Args:
            domain: Domain to assess

        Returns:
            Risk assessment dictionary
        """
        return self.reputation_model.get_risk_assessment(domain)

    # ==================== Email Analysis ====================

    def analyze_email(
        self,
        sender: str,
        recipient: str,
        subject: str,
        body: str,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Analyze an email for security threats

        Args:
            sender: Sender email address
            recipient: Recipient email address
            subject: Email subject
            body: Email body
            **kwargs: Additional email properties

        Returns:
            Security analysis report
        """
        email = Email(
            sender=sender,
            recipient=recipient,
            subject=subject,
            body=body,
            **{k: v for k, v in kwargs.items() if k == 'timestamp'}
        )

        report = self.email_system.analyze_email(email)
        return self._report_to_dict(report)

    def analyze_emails(
        self,
        emails: List[Dict[str, str]]
    ) -> List[Dict[str, Any]]:
        """
        Analyze multiple emails

        Args:
            emails: List of email dictionaries with sender, recipient, subject, body

        Returns:
            List of security reports
        """
        email_objects = []
        for email_data in emails:
            email = Email(
                sender=email_data["sender"],
                recipient=email_data["recipient"],
                subject=email_data["subject"],
                body=email_data["body"],
            )
            email_objects.append(email)

        reports = self.email_system.batch_analyze_emails(email_objects)
        return [self._report_to_dict(report) for report in reports]

    def get_email_summary(self, reports: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate summary from multiple email analysis reports

        Args:
            reports: List of email analysis reports

        Returns:
            Summary statistics
        """
        if not reports:
            return {}

        # Reconstruct Email objects from reports
        emails = []
        for report in reports:
            if "error" in report:
                continue
            email_data = report["email"]
            email = Email(
                sender=email_data["sender"],
                recipient=email_data["recipient"],
                subject=email_data["subject"],
                body="",
            )
            emails.append(email)

        # Create reports for summary
        sample_reports = self.email_system.batch_analyze_emails(emails[:5])
        if sample_reports:
            return self.email_system.get_summary_report(sample_reports)

        return {}

    # ==================== Filtering & Decision Making ====================

    def filter_safe_emails(
        self,
        emails: List[Dict[str, str]],
        min_score: float = 60.0
    ) -> List[Dict[str, Any]]:
        """
        Filter emails by safety score

        Args:
            emails: List of email dictionaries
            min_score: Minimum reputation score to consider safe

        Returns:
            List of safe emails with their reports
        """
        reports = self.analyze_emails(emails)
        safe_reports = []

        for report in reports:
            if "error" in report:
                continue
            if report["security"]["is_safe"] and \
               report["sender_domain_analysis"]["reputation_score"] >= min_score:
                safe_reports.append(report)

        return safe_reports

    def filter_suspicious_emails(
        self,
        emails: List[Dict[str, str]],
        max_score: float = 40.0
    ) -> List[Dict[str, Any]]:
        """
        Filter emails by suspicion level

        Args:
            emails: List of email dictionaries
            max_score: Maximum reputation score to consider suspicious

        Returns:
            List of suspicious emails with their reports
        """
        reports = self.analyze_emails(emails)
        suspicious_reports = []

        for report in reports:
            if "error" in report:
                suspicious_reports.append(report)
                continue
            if not report["security"]["is_safe"] or \
               report["sender_domain_analysis"]["reputation_score"] <= max_score:
                suspicious_reports.append(report)

        return suspicious_reports

    def get_critical_threats(self, reports: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Get emails with critical threats

        Args:
            reports: List of email analysis reports

        Returns:
            List of critical threat emails
        """
        return [
            r for r in reports
            if r.get("security", {}).get("threat_level") == "CRITICAL"
        ]

    # ==================== Utility Methods ====================

    def check_domain_whitelist(
        self,
        domain: str,
        whitelist_score: float = 80.0
    ) -> bool:
        """
        Check if domain is in whitelist (high reputation)

        Args:
            domain: Domain to check
            whitelist_score: Minimum score for whitelist

        Returns:
            True if domain is safe, False otherwise
        """
        analysis = self.reputation_model.analyze_domain(domain)
        return analysis.reputation_score >= whitelist_score

    def check_domain_blacklist(
        self,
        domain: str,
        blacklist_score: float = 20.0
    ) -> bool:
        """
        Check if domain is in blacklist (low reputation)

        Args:
            domain: Domain to check
            blacklist_score: Maximum score for blacklist

        Returns:
            True if domain is malicious, False otherwise
        """
        analysis = self.reputation_model.analyze_domain(domain)
        return analysis.reputation_score <= blacklist_score

    def get_domain_insights(self, domain: str) -> Dict[str, Any]:
        """
        Get detailed insights about a domain

        Args:
            domain: Domain to analyze

        Returns:
            Comprehensive domain insights
        """
        analysis = self.reputation_model.analyze_domain(domain)

        return {
            "domain": domain,
            "reputation": {
                "score": analysis.reputation_score,
                "risk_level": analysis.risk_level,
                "summary": analysis.analysis_summary,
            },
            "indicators": {
                "trust": analysis.trust_indicators,
                "risk": analysis.risk_factors,
            },
            "recommendations": analysis.recommendations,
            "action_required": analysis.reputation_score < 60,
            "analyzed_at": analysis.timestamp.isoformat(),
        }

    # ==================== Conversion Methods ====================

    @staticmethod
    def _analysis_to_dict(analysis: ReputationAnalysis) -> Dict[str, Any]:
        """Convert ReputationAnalysis to dictionary"""
        return {
            "domain": analysis.domain,
            "reputation_score": analysis.reputation_score,
            "risk_level": analysis.risk_level,
            "trust_indicators": analysis.trust_indicators,
            "risk_factors": analysis.risk_factors,
            "analysis_summary": analysis.analysis_summary,
            "recommendations": analysis.recommendations,
            "timestamp": analysis.timestamp.isoformat(),
        }

    @staticmethod
    def _report_to_dict(report: EmailSecurityReport) -> Dict[str, Any]:
        """Convert EmailSecurityReport to dictionary"""
        return {
            "email": {
                "sender": report.email.sender,
                "recipient": report.email.recipient,
                "subject": report.email.subject,
                "timestamp": report.email.timestamp.isoformat(),
            },
            "sender_domain_analysis": (
                DomainReputationAPI._analysis_to_dict(report.sender_domain_analysis)
                if report.sender_domain_analysis else None
            ),
            "recipient_domain_analysis": (
                DomainReputationAPI._analysis_to_dict(report.recipient_domain_analysis)
                if report.recipient_domain_analysis else None
            ),
            "security": {
                "is_safe": report.is_safe,
                "threat_level": report.threat_level,
                "confidence_score": report.confidence_score,
                "flags": report.flags,
                "recommendations": report.recommendations,
            },
            "report_timestamp": report.timestamp.isoformat(),
        }

    # ==================== JSON Export ====================

    def export_analysis_json(self, analysis: Dict[str, Any]) -> str:
        """
        Export analysis as JSON string

        Args:
            analysis: Analysis dictionary

        Returns:
            JSON string
        """
        return json.dumps(analysis, indent=2, default=str)

    def export_report_json(self, report: Dict[str, Any]) -> str:
        """
        Export report as JSON string

        Args:
            report: Report dictionary

        Returns:
            JSON string
        """
        return json.dumps(report, indent=2, default=str)

    # ==================== Batch Operations ====================

    def analyze_csv_domains(self, csv_data: str) -> List[Dict[str, Any]]:
        """
        Analyze domains from CSV format

        Args:
            csv_data: CSV string with domains (one per line)

        Returns:
            List of analysis results
        """
        domains = [line.strip() for line in csv_data.split("\n") if line.strip()]
        return self.analyze_domains(domains)

    def analyze_csv_emails(self, csv_data: str) -> List[Dict[str, Any]]:
        """
        Analyze emails from CSV format

        Args:
            csv_data: CSV string with format: sender,recipient,subject,body

        Returns:
            List of analysis reports
        """
        emails = []
        for line in csv_data.strip().split("\n"):
            if not line.strip():
                continue
            parts = line.split(",", 3)
            if len(parts) >= 4:
                emails.append({
                    "sender": parts[0].strip(),
                    "recipient": parts[1].strip(),
                    "subject": parts[2].strip(),
                    "body": parts[3].strip(),
                })

        return self.analyze_emails(emails)
