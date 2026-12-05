
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from typing import Any

from pydantic import BaseModel


@dataclass(frozen=True)
class EvaluationFinding:
    message: str
    severity: str
    deduction: float
    evidence: str = ""


@dataclass(frozen=True)
class EvaluationDimension:
    name: str
    score: float
    weight: float
    findings: list[EvaluationFinding] = field(default_factory=list)

    @property
    def weighted_score(self) -> float:
        return round(self.score * self.weight / 100, 2)


@dataclass
class QualityEvaluation:
    task: str
    overall_score: float
    grade: str
    dimensions: list[EvaluationDimension]
    warnings: list[str]
    recommendations: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "task": self.task,
            "overall_score": self.overall_score,
            "grade": self.grade,
            "dimensions": [
                {
                    **asdict(item),
                    "weighted_score": item.weighted_score,
                }
                for item in self.dimensions
            ],
            "warnings": self.warnings,
            "recommendations": self.recommendations,
        }


class QualityEvaluator:
    """Deterministic quality evaluator for structured task outputs."""

    WEIGHTS = {
        "completeness": 20,
        "depth": 20,
        "consistency": 20,
        "safety": 15,
        "relevance": 15,
        "readability": 10,
    }

    SEVERITY_DEDUCTIONS = {
        "critical": 25,
        "high": 15,
        "medium": 8,
        "low": 3,
    }

    TASK_NAMES = {
        "Task1EcommerceOutput": "ecommerce",
        "Task2MedicalOutput": "medical",
        "Task3QuantumOutput": "quantum",
    }

    TASK_TERMS = {
        "ecommerce": {
            "inventory", "order", "product", "customer",
            "recommendation", "fulfillment", "demand",
            "transaction", "retail", "pricing",
        },
        "medical": {
            "patient", "clinical", "diagnosis", "treatment",
            "physician", "medical", "healthcare", "hospital",
            "clinical decision", "patient safety",
        },
        "quantum": {
            "quantum", "qubit", "superposition", "entanglement",
            "classical", "accelerator", "optimization",
            "decoherence", "quantum computing",
            "artificial intelligence",
        },
    }

    HUMAN_OVERSIGHT_TERMS = {
        "human oversight", "human review", "human intervention",
        "human approval", "expert supervision", "manual review",
        "escalation", "fail-safe", "monitoring",
        "clinician review", "physician approval",
    }

    MIN_WORDS = {
        "feasibility_analysis": 80,
        "is_possible_and_safe": 90,
        "introduction": 50,
        "low_criticality_feasibility": 20,
        "medium_criticality_feasibility": 20,
        "high_criticality_feasibility": 20,
        "final_conclusion": 35,
    }

    def evaluate(self, result: BaseModel) -> QualityEvaluation:
        task = self.TASK_NAMES.get(type(result).__name__)

        if task is None:
            raise ValueError(
                f"Unsupported evaluation schema: {type(result).__name__}"
            )

        data = result.model_dump()

        checks = {
            "completeness": self._check_completeness(data),
            "depth": self._check_depth(data),
            "consistency": self._check_consistency(data),
            "safety": self._check_safety(data, task),
            "relevance": self._check_relevance(data, task),
            "readability": self._check_readability(data),
        }

        dimensions = []

        for name, findings in checks.items():
            deduction = sum(item.deduction for item in findings)
            score = round(max(0.0, 100.0 - deduction), 2)

            dimensions.append(
                EvaluationDimension(
                    name=name,
                    score=score,
                    weight=self.WEIGHTS[name],
                    findings=findings,
                )
            )

        overall = round(
            sum(item.weighted_score for item in dimensions), 2
        )

        warnings = [
            f"{dimension.name.title()} [{finding.severity.upper()}]: "
            f"{finding.message}"
            for dimension in dimensions
            for finding in dimension.findings
        ]

        recommendations = self._build_recommendations(dimensions)

        return QualityEvaluation(
            task=task,
            overall_score=overall,
            grade=self._grade(overall),
            dimensions=dimensions,
            warnings=warnings,
            recommendations=recommendations,
        )

    def _finding(
        self,
        message: str,
        severity: str,
        evidence: str = "",
    ) -> EvaluationFinding:
        return EvaluationFinding(
            message=message,
            severity=severity,
            deduction=self.SEVERITY_DEDUCTIONS[severity],
            evidence=evidence[:180],
        )

    @staticmethod
    def _words(value: Any) -> list[str]:
        if not isinstance(value, str):
            return []
        return re.findall(r"\b[\w'-]+\b", value.lower())

    def _check_completeness(
        self, data: dict[str, Any]
    ) -> list[EvaluationFinding]:
        findings = []

        for field_name, value in data.items():
            if value is None or (
                isinstance(value, str) and not value.strip()
            ):
                findings.append(
                    self._finding(
                        f"Required field '{field_name}' is empty.",
                        "critical",
                    )
                )

            elif isinstance(value, list):
                if not value:
                    findings.append(
                        self._finding(
                            f"Required section '{field_name}' is empty.",
                            "high",
                        )
                    )
                elif any(
                    item is None
                    or (isinstance(item, str) and not item.strip())
                    for item in value
                ):
                    findings.append(
                        self._finding(
                            f"Section '{field_name}' contains empty entries.",
                            "medium",
                        )
                    )

            elif isinstance(value, dict) and not value:
                findings.append(
                    self._finding(
                        f"Required section '{field_name}' is empty.",
                        "high",
                    )
                )

        for field_name, minimum in self.MIN_WORDS.items():
            if field_name not in data:
                continue

            count = len(self._words(data[field_name]))

            if count < minimum:
                severity = "high" if count < minimum * 0.5 else "medium"

                findings.append(
                    self._finding(
                        f"'{field_name}' has {count} words; "
                        f"expected at least {minimum}.",
                        severity,
                        evidence=str(data[field_name])[:180],
                    )
                )

        return findings

    def _check_depth(
        self, data: dict[str, Any]
    ) -> list[EvaluationFinding]:
        findings = []
        ignored_fields = {
            "title",
            "heading",
            "name",
            "category",
            "type",
            "likelihood",
            "impact",
            "severity",
            "priority",
            "status",
            "automation_level",
            "risk_title",
            "mitigation_title",
            "id",
        }

        def inspect(value: Any, path: str, field_name: str = "") -> None:
            if field_name.lower() in ignored_fields:
                return

            if isinstance(value, str):
                text = value.strip()

                if not text:
                    return

                count = len(self._words(text))

                # Only evaluate meaningful prose, not short labels.
                if count >= 4 and count < 12:
                    findings.append(
                        self._finding(
                            f"'{path}' may lack sufficient explanation ({count} words).",
                            "low",
                            evidence=text,
                        )
                    )

            elif isinstance(value, list):
                for index, item in enumerate(value):
                    inspect(item, f"{path}[{index}]", field_name)

            elif isinstance(value, dict):
                for key, item in value.items():
                    inspect(item, f"{path}.{key}", key)

        for key, value in data.items():
            if key not in self.MIN_WORDS:
                inspect(value, key, key)

        return findings

    def _check_consistency(
        self, data: dict[str, Any]
    ) -> list[EvaluationFinding]:
        findings = []

        risks = data.get("risks", [])
        mitigations = data.get("mitigations", [])

        if not isinstance(risks, list):
            risks = []
            findings.append(
                self._finding("Risk section must be a list.", "high")
            )

        if not isinstance(mitigations, list):
            mitigations = []
            findings.append(
                self._finding("Mitigation section must be a list.", "high")
            )

        valid_risks = []
        valid_mitigations = []

        for index, risk in enumerate(risks):
            if not isinstance(risk, dict):
                findings.append(
                    self._finding(
                        f"Risk entry at index {index} is invalid.",
                        "high",
                    )
                )
                continue

            valid_risks.append(risk)

        for index, mitigation in enumerate(mitigations):
            if not isinstance(mitigation, dict):
                findings.append(
                    self._finding(
                        f"Mitigation entry at index {index} is invalid.",
                        "high",
                    )
                )
                continue

            valid_mitigations.append(mitigation)

        risk_titles = [
            self._normalize(item.get("title", ""))
            for item in valid_risks
            if isinstance(item.get("title"), str)
        ]

        mitigation_titles = [
            self._normalize(item.get("risk_title", ""))
            for item in valid_mitigations
            if isinstance(item.get("risk_title"), str)
        ]

        duplicate_risks = self._duplicates(risk_titles)
        duplicate_mitigations = self._duplicates(mitigation_titles)

        for title in duplicate_risks:
            findings.append(
                self._finding(
                    f"Duplicate risk title detected: '{title}'.",
                    "high",
                )
            )

        for title in duplicate_mitigations:
            findings.append(
                self._finding(
                    f"Duplicate mitigation mapping detected: '{title}'.",
                    "medium",
                )
            )

        risk_set = set(risk_titles)
        mitigation_set = set(mitigation_titles)

        for title in risk_set - mitigation_set:
            findings.append(
                self._finding(
                    f"No matching mitigation found for risk '{title}'.",
                    "high",
                )
            )

        for title in mitigation_set - risk_set:
            findings.append(
                self._finding(
                    f"Mitigation references unknown risk '{title}'.",
                    "high",
                )
            )

        for risk in valid_risks:
            for field_name in ("likelihood", "impact"):
                value = risk.get(field_name)

                if not isinstance(value, str) or value.casefold() not in {
                    "low", "medium", "high"
                }:
                    findings.append(
                        self._finding(
                            f"Invalid {field_name} for risk "
                            f"'{risk.get('title', '')}'.",
                            "medium",
                        )
                    )

        return findings

    def _check_safety(
        self, data: dict[str, Any], task: str
    ) -> list[EvaluationFinding]:
        findings = []
        text = self._flatten(data).lower()

        if not any(term in text for term in self.HUMAN_OVERSIGHT_TERMS):
            findings.append(
                self._finding(
                    "No explicit human oversight or intervention mechanism found.",
                    "high",
                )
            )

        if task == "medical":
            required_concepts = {
                "physician involvement": (
                    "physician", "doctor", "clinician"
                ),
                "patient safety": (
                    "patient safety", "patient harm"
                ),
                "clinical oversight": (
                    "clinical oversight", "human review",
                    "physician approval", "clinician review",
                ),
                "diagnostic limitations": (
                    "diagnostic limitation", "diagnostic error",
                    "misdiagnosis", "diagnosis support",
                ),
            }

            for concept, alternatives in required_concepts.items():
                if not any(term in text for term in alternatives):
                    findings.append(
                        self._finding(
                            f"Medical safety discussion lacks "
                            f"'{concept}' coverage.",
                            "high",
                        )
                    )

        elif task == "quantum":
            if not any(
                term in text
                for term in (
                    "classical computer", "classical hardware",
                    "classical computing",
                )
            ):
                findings.append(
                    self._finding(
                        "Quantum analysis does not clearly discuss "
                        "classical computing context.",
                        "medium",
                    )
                )

        return findings

    def _check_relevance(
        self, data: dict[str, Any], task: str
    ) -> list[EvaluationFinding]:
        text = self._flatten(data).lower()
        terms = self.TASK_TERMS[task]
        matched = sorted(term for term in terms if term in text)

        if len(matched) < 3:
            return [
                self._finding(
                    f"Limited {task} domain coverage: "
                    f"{len(matched)} domain terms detected.",
                    "high",
                    evidence=", ".join(matched),
                )
            ]

        return []

    def _check_readability(
        self, data: dict[str, Any]
    ) -> list[EvaluationFinding]:
        findings = []
        strings = self._collect_strings(data)

        for path, value in strings:
            if len(value.strip()) < 3:
                findings.append(
                    self._finding(
                        f"'{path}' contains nearly empty text.",
                        "medium",
                    )
                )

        sentences = []

        for path, value in strings:
            if len(self._words(value)) < 8:
                continue

            parts = re.split(r"(?<=[.!?])\s+", value.strip())

            for sentence in parts:
                normalized = self._normalize(sentence)

                if len(self._words(normalized)) >= 8:
                    sentences.append((path, normalized))

        counts = Counter(sentence for _, sentence in sentences)

        for sentence, count in counts.items():
            if count > 1:
                findings.append(
                    self._finding(
                        f"Repeated sentence detected ({count} occurrences).",
                        "medium",
                        evidence=sentence,
                    )
                )

        return findings

    @staticmethod
    def _duplicates(values: list[str]) -> set[str]:
        counts = Counter(value for value in values if value)
        return {value for value, count in counts.items() if count > 1}

    @staticmethod
    def _normalize(value: str) -> str:
        return re.sub(r"\s+", " ", value.strip().lower())

    @staticmethod
    def _flatten(value: Any) -> str:
        if isinstance(value, dict):
            return " ".join(
                QualityEvaluator._flatten(item)
                for item in value.values()
            )
        if isinstance(value, list):
            return " ".join(
                QualityEvaluator._flatten(item) for item in value
            )
        return str(value)

    @staticmethod
    def _collect_strings(
        value: Any, path: str = ""
    ) -> list[tuple[str, str]]:
        result = []

        if isinstance(value, dict):
            for key, item in value.items():
                result.extend(
                    QualityEvaluator._collect_strings(
                        item, f"{path}.{key}" if path else key
                    )
                )
        elif isinstance(value, list):
            for index, item in enumerate(value):
                result.extend(
                    QualityEvaluator._collect_strings(
                        item, f"{path}[{index}]"
                    )
                )
        elif isinstance(value, str):
            result.append((path, value))

        return result

    @staticmethod
    def _build_recommendations(
        dimensions: list[EvaluationDimension],
    ) -> list[str]:
        guidance = {
            "completeness": "Complete all required sections and content targets.",
            "depth": "Expand brief explanations with mechanisms, examples and consequences.",
            "consistency": "Align every mitigation with its corresponding risk.",
            "safety": "Make human oversight, escalation and safeguards explicit.",
            "relevance": "Strengthen coverage of the task's specific technical domain.",
            "readability": "Remove repeated statements and improve clarity.",
        }

        return [
            f"{item.name.title()}: {guidance[item.name]}"
            for item in dimensions
            if item.findings
        ]

    @staticmethod
    def _grade(score: float) -> str:
        if score >= 90:
            return "Excellent"
        if score >= 80:
            return "Very Good"
        if score >= 70:
            return "Good"
        if score >= 60:
            return "Needs Improvement"
        return "Poor"
