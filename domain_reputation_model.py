"""
Domain Reputation Model using Groq LLM
"""
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
import json


class ReputationAnalysis(BaseModel):
    """Model for domain reputation analysis result"""
    domain: str = Field(..., description="The domain being analyzed")
    reputation_score: float = Field(..., ge=0, le=100, description="Reputation score from 0-100")
    risk_level: str = Field(..., description="Risk level: LOW, MEDIUM, HIGH")
    trust_indicators: list[str] = Field(default_factory=list, description="Positive trust indicators")
    risk_factors: list[str] = Field(default_factory=list, description="Identified risk factors")
    analysis_summary: str = Field(..., description="Brief summary of analysis")
    recommendations: list[str] = Field(default_factory=list, description="Security recommendations")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Analysis timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "domain": "example.com",
                "reputation_score": 85.5,
                "risk_level": "LOW",
                "trust_indicators": ["SPF record configured", "DMARC policy in place"],
                "risk_factors": [],
                "analysis_summary": "Domain has strong reputation with proper email authentication",
                "recommendations": ["Monitor for phishing attacks"],
                "timestamp": "2024-01-01T10:00:00"
            }
        }


class DomainReputationRequest(BaseModel):
    """Request model for domain reputation analysis"""
    domain: str = Field(..., description="Domain to analyze")
    check_dns_records: bool = Field(default=True, description="Whether to check DNS records")
    check_phishing_patterns: bool = Field(default=True, description="Whether to analyze phishing patterns")
    include_historical_data: bool = Field(default=False, description="Include historical reputation data")


class GroqDomainReputationModel:
    """
    LLM-based domain reputation analyzer using Groq API
    """

    def __init__(self, api_key: str, model: str = "mixtral-8x7b-32768"):
        """
        Initialize the domain reputation model

        Args:
            api_key: Groq API key
            model: Model to use (default: mixtral-8x7b-32768)
        """
        try:
            from groq import Groq
        except ImportError:
            raise ImportError("groq package not installed. Install with: pip install groq")

        self.client = Groq(api_key=api_key)
        # Model fallback list in case some models are decommissioned
        self.model = model
        self.fallback_models = [
            "mixtral-8x7b-32768",
            "llama-3.1-70b-versatile",
            "llama-3.1-8b-instant",
            "llama2-70b-4096",
            "gemma-7b-it"
        ]

    def _create_analysis_prompt(self, domain: str, request: DomainReputationRequest) -> str:
        """
        Create a detailed prompt for LLM analysis

        Args:
            domain: Domain to analyze
            request: Analysis request parameters

        Returns:
            Formatted prompt string
        """
        prompt = f"""Analyze the domain reputation for: {domain}

Please provide a comprehensive reputation analysis in JSON format with the following structure:
{{
    "reputation_score": <0-100 float>,
    "risk_level": "<LOW|MEDIUM|HIGH>",
    "trust_indicators": [<list of positive indicators>],
    "risk_factors": [<list of identified risks>],
    "analysis_summary": "<brief summary>",
    "recommendations": [<list of recommendations>]
}}

Analysis Guidelines:
1. Reputation Score (0-100):
   - 80-100: Trusted domain with strong reputation
   - 60-79: Generally safe with minor concerns
   - 40-59: Moderate risk, requires caution
   - 20-39: High risk, likely suspicious
   - 0-19: Critical risk, likely malicious

2. Consider these factors:
   - Domain age and history
   - SSL/TLS certificate status
   - SPF, DKIM, DMARC authentication
   - Known phishing/spam associations
   - Domain registrar reputation
   - DNS configuration quality
   - Hosting provider reputation
   - WHOIS information transparency

3. Trust Indicators (positive signals):
   - Valid SSL certificate
   - Proper email authentication (SPF, DKIM, DMARC)
   - Established domain (age > 1 year)
   - Reputable hosting provider
   - Transparent WHOIS data
   - Company website verification
   - No known security breaches

4. Risk Factors (negative signals):
   - New domain registration
   - Missing authentication records
   - Self-signed SSL certificate
   - Known phishing patterns
   - Suspicious TLD
   - Privacy hidden WHOIS
   - Multiple security incidents
   - Blacklist presence

Provide ONLY valid JSON output, no additional text.
"""
        return prompt

    def analyze_domain(
        self,
        domain: str,
        check_dns_records: bool = True,
        check_phishing_patterns: bool = True,
        include_historical_data: bool = False,
    ) -> ReputationAnalysis:
        """
        Analyze domain reputation using Groq LLM

        Args:
            domain: Domain to analyze
            check_dns_records: Whether to check DNS records
            check_phishing_patterns: Whether to check for phishing patterns
            include_historical_data: Whether to include historical data

        Returns:
            ReputationAnalysis object with detailed analysis
        """
        # Create request object
        request = DomainReputationRequest(
            domain=domain,
            check_dns_records=check_dns_records,
            check_phishing_patterns=check_phishing_patterns,
            include_historical_data=include_historical_data,
        )

        # Generate prompt
        prompt = self._create_analysis_prompt(domain, request)

        # Try to call Groq API with fallback models
        models_to_try = [self.model] + [m for m in self.fallback_models if m != self.model]
        message = None
        last_error = None
        
        try:
            for model in models_to_try:
                try:
                    # Call Groq API
                    message = self.client.chat.completions.create(
                        messages=[{"role": "user", "content": prompt}],
                        model=model,
                        temperature=0.3,  # Lower temperature for consistent analysis
                        max_tokens=1024,
                    )
                    break  # Success, exit the loop
                except Exception as e:
                    last_error = e
                    continue  # Try next model
            
            if message is None:
                raise Exception(f"Failed to analyze domain with any available model. Last error: {last_error}")

            # Extract response
            response_text = message.choices[0].message.content

            # Parse JSON response
            analysis_data = json.loads(response_text)

            # Create ReputationAnalysis object
            analysis = ReputationAnalysis(
                domain=domain,
                reputation_score=float(analysis_data.get("reputation_score", 50)),
                risk_level=analysis_data.get("risk_level", "MEDIUM"),
                trust_indicators=analysis_data.get("trust_indicators", []),
                risk_factors=analysis_data.get("risk_factors", []),
                analysis_summary=analysis_data.get("analysis_summary", ""),
                recommendations=analysis_data.get("recommendations", []),
            )

            return analysis

        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse LLM response as JSON: {e}")
        except Exception as e:
            raise RuntimeError(f"Error analyzing domain {domain}: {str(e)}")

    def batch_analyze_domains(self, domains: list[str]) -> list[ReputationAnalysis]:
        """
        Analyze multiple domains

        Args:
            domains: List of domains to analyze

        Returns:
            List of ReputationAnalysis objects
        """
        results = []
        for domain in domains:
            try:
                analysis = self.analyze_domain(domain)
                results.append(analysis)
            except Exception as e:
                print(f"Error analyzing {domain}: {str(e)}")
                continue

        return results

    def get_risk_assessment(self, domain: str) -> Dict[str, Any]:
        """
        Get a simplified risk assessment for quick decisions

        Args:
            domain: Domain to assess

        Returns:
            Dictionary with risk assessment
        """
        analysis = self.analyze_domain(domain)

        is_safe = analysis.reputation_score >= 60
        is_suspicious = analysis.reputation_score < 30

        return {
            "domain": domain,
            "safe": is_safe,
            "suspicious": is_suspicious,
            "score": analysis.reputation_score,
            "risk_level": analysis.risk_level,
            "action": self._get_recommended_action(analysis.reputation_score),
        }

    @staticmethod
    def _get_recommended_action(score: float) -> str:
        """
        Get recommended action based on reputation score

        Args:
            score: Reputation score

        Returns:
            Recommended action string
        """
        if score >= 80:
            return "ALLOW"
        elif score >= 60:
            return "ALLOW_WITH_MONITORING"
        elif score >= 40:
            return "REVIEW_MANUALLY"
        elif score >= 20:
            return "FLAG_FOR_VERIFICATION"
        else:
            return "BLOCK"
