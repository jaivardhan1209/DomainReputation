"""
Email System Integration with Domain Reputation
"""
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from domain_reputation_model import GroqDomainReputationModel, ReputationAnalysis
from datetime import datetime


@dataclass
class Email:
    """Email message representation"""
    sender: str
    recipient: str
    subject: str
    body: str
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()

    @property
    def sender_domain(self) -> str:
        """Extract domain from sender email"""
        return self.sender.split("@")[1] if "@" in self.sender else ""

    @property
    def recipient_domain(self) -> str:
        """Extract domain from recipient email"""
        return self.recipient.split("@")[1] if "@" in self.recipient else ""


@dataclass
class EmailSecurityReport:
    """Security report for email analysis"""
    email: Email
    sender_domain_analysis: Optional[ReputationAnalysis]
    recipient_domain_analysis: Optional[ReputationAnalysis]
    is_safe: bool
    threat_level: str
    confidence_score: float
    flags: List[str]
    recommendations: List[str]
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()

    def to_dict(self) -> Dict[str, Any]:
        """Convert report to dictionary"""
        return {
            "email": {
                "sender": self.email.sender,
                "recipient": self.email.recipient,
                "subject": self.email.subject,
                "timestamp": self.email.timestamp.isoformat(),
            },
            "sender_domain_analysis": (
                self.sender_domain_analysis.model_dump() if self.sender_domain_analysis else None
            ),
            "recipient_domain_analysis": (
                self.recipient_domain_analysis.model_dump() if self.recipient_domain_analysis else None
            ),
            "security": {
                "is_safe": self.is_safe,
                "threat_level": self.threat_level,
                "confidence_score": self.confidence_score,
                "flags": self.flags,
                "recommendations": self.recommendations,
            },
            "report_timestamp": self.timestamp.isoformat(),
        }


class EmailReputationSystem:
    """
    Email security system using domain reputation analysis
    """

    def __init__(self, groq_api_key: str):
        """
        Initialize the email reputation system

        Args:
            groq_api_key: Groq API key for LLM analysis
        """
        self.reputation_model = GroqDomainReputationModel(api_key=groq_api_key)
        self.analysis_cache: Dict[str, ReputationAnalysis] = {}

    def analyze_email(self, email: Email) -> EmailSecurityReport:
        """
        Analyze email for security threats using domain reputation

        Args:
            email: Email to analyze

        Returns:
            EmailSecurityReport with security assessment
        """
        # Analyze sender domain
        sender_domain = email.sender_domain
        sender_analysis = self._get_or_analyze_domain(sender_domain) if sender_domain else None

        # Analyze recipient domain
        recipient_domain = email.recipient_domain
        recipient_analysis = self._get_or_analyze_domain(recipient_domain) if recipient_domain else None

        # Generate security report
        flags, is_safe, threat_level = self._assess_email_security(
            email, sender_analysis, recipient_analysis
        )

        # Calculate confidence score
        confidence_score = self._calculate_confidence(sender_analysis, recipient_analysis)

        # Generate recommendations
        recommendations = self._generate_recommendations(
            email, sender_analysis, recipient_analysis, flags
        )

        report = EmailSecurityReport(
            email=email,
            sender_domain_analysis=sender_analysis,
            recipient_domain_analysis=recipient_analysis,
            is_safe=is_safe,
            threat_level=threat_level,
            confidence_score=confidence_score,
            flags=flags,
            recommendations=recommendations,
        )

        return report

    def _get_or_analyze_domain(self, domain: str) -> Optional[ReputationAnalysis]:
        """
        Get cached analysis or perform new analysis

        Args:
            domain: Domain to analyze

        Returns:
            ReputationAnalysis or None
        """
        if domain in self.analysis_cache:
            return self.analysis_cache[domain]

        try:
            analysis = self.reputation_model.analyze_domain(domain)
            self.analysis_cache[domain] = analysis
            return analysis
        except Exception as e:
            print(f"Error analyzing domain {domain}: {str(e)}")
            return None

    def _assess_email_security(
        self,
        email: Email,
        sender_analysis: Optional[ReputationAnalysis],
        recipient_analysis: Optional[ReputationAnalysis],
    ) -> tuple[List[str], bool, str]:
        """
        Assess email security based on domain analysis

        Args:
            email: Email to assess
            sender_analysis: Sender domain reputation analysis
            recipient_analysis: Recipient domain reputation analysis

        Returns:
            Tuple of (flags, is_safe, threat_level)
        """
        flags = []
        threat_scores = []

        # Check sender domain
        if sender_analysis:
            if sender_analysis.risk_level == "HIGH":
                flags.append(f"High-risk sender domain: {email.sender_domain}")
                threat_scores.append(3)
            elif sender_analysis.risk_level == "MEDIUM":
                flags.append(f"Medium-risk sender domain: {email.sender_domain}")
                threat_scores.append(2)

            if sender_analysis.reputation_score < 30:
                flags.append("Sender domain has poor reputation")

        # Check recipient domain
        if recipient_analysis:
            if recipient_analysis.risk_level == "HIGH":
                flags.append(f"High-risk recipient domain: {email.recipient_domain}")

        # Check for phishing patterns
        if sender_analysis and any("phishing" in factor.lower() for factor in sender_analysis.risk_factors):
            flags.append("Known phishing patterns detected in sender domain")
            threat_scores.append(3)

        # Check for spoofing
        if sender_analysis and sender_analysis.reputation_score < 40:
            flags.append("Domain may be spoofed or compromised")
            threat_scores.append(2)

        # Determine overall safety and threat level
        if threat_scores:
            avg_threat = sum(threat_scores) / len(threat_scores)
            is_safe = avg_threat < 1.5
            if avg_threat >= 2.5:
                threat_level = "CRITICAL"
            elif avg_threat >= 2:
                threat_level = "HIGH"
            elif avg_threat >= 1:
                threat_level = "MEDIUM"
            else:
                threat_level = "LOW"
        else:
            is_safe = True
            threat_level = "LOW"

        return flags, is_safe, threat_level

    @staticmethod
    def _calculate_confidence(
        sender_analysis: Optional[ReputationAnalysis],
        recipient_analysis: Optional[ReputationAnalysis],
    ) -> float:
        """
        Calculate confidence score for the assessment

        Args:
            sender_analysis: Sender domain analysis
            recipient_analysis: Recipient domain analysis

        Returns:
            Confidence score (0-1)
        """
        confidence = 0.5  # Base confidence

        if sender_analysis:
            # Higher reputation score increases confidence
            confidence += sender_analysis.reputation_score / 200  # Max 0.5

        if recipient_analysis:
            # Higher recipient reputation increases confidence slightly
            confidence += recipient_analysis.reputation_score / 400  # Max 0.25

        return min(confidence, 1.0)

    @staticmethod
    def _generate_recommendations(
        email: Email,
        sender_analysis: Optional[ReputationAnalysis],
        recipient_analysis: Optional[ReputationAnalysis],
        flags: List[str],
    ) -> List[str]:
        """
        Generate security recommendations

        Args:
            email: Email being analyzed
            sender_analysis: Sender domain analysis
            recipient_analysis: Recipient domain analysis
            flags: Security flags found

        Returns:
            List of recommendations
        """
        recommendations = []

        if flags:
            recommendations.append("Review email content for suspicious content")

        if sender_analysis:
            if sender_analysis.risk_level == "HIGH":
                recommendations.append("Consider moving email to spam/quarantine")
                recommendations.append("Do not click links or download attachments")
            elif sender_analysis.risk_level == "MEDIUM":
                recommendations.append("Verify sender identity through alternative means")

            recommendations.extend(sender_analysis.recommendations)

        recommendations.append("Enable multi-factor authentication on email account")

        return list(set(recommendations))  # Remove duplicates

    def batch_analyze_emails(self, emails: List[Email]) -> List[EmailSecurityReport]:
        """
        Analyze multiple emails

        Args:
            emails: List of emails to analyze

        Returns:
            List of EmailSecurityReport objects
        """
        return [self.analyze_email(email) for email in emails]

    def get_summary_report(self, reports: List[EmailSecurityReport]) -> Dict[str, Any]:
        """
        Generate summary report for multiple emails

        Args:
            reports: List of EmailSecurityReport objects

        Returns:
            Summary statistics and insights
        """
        total = len(reports)
        safe_count = sum(1 for r in reports if r.is_safe)
        critical_count = sum(1 for r in reports if r.threat_level == "CRITICAL")
        high_threat_count = sum(1 for r in reports if r.threat_level == "HIGH")

        all_flags = []
        for report in reports:
            all_flags.extend(report.flags)

        return {
            "total_emails_analyzed": total,
            "safe_emails": safe_count,
            "percentage_safe": (safe_count / total * 100) if total > 0 else 0,
            "critical_threat_emails": critical_count,
            "high_threat_emails": high_threat_count,
            "average_confidence": sum(r.confidence_score for r in reports) / total if total > 0 else 0,
            "most_common_flags": self._get_top_flags(all_flags, 5),
            "timestamp": datetime.utcnow().isoformat(),
        }

    @staticmethod
    def _get_top_flags(flags: List[str], top_n: int = 5) -> List[Dict[str, Any]]:
        """
        Get the most common flags

        Args:
            flags: List of all flags
            top_n: Number of top flags to return

        Returns:
            List of flag statistics
        """
        flag_counts = {}
        for flag in flags:
            flag_counts[flag] = flag_counts.get(flag, 0) + 1

        sorted_flags = sorted(flag_counts.items(), key=lambda x: x[1], reverse=True)
        return [{"flag": flag, "count": count} for flag, count in sorted_flags[:top_n]]
