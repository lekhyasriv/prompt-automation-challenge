
from typing import List
from pydantic import BaseModel, Field


class EcommerceExample(BaseModel):
    title: str = Field(
        description="Name of the automation task with automation level in parentheses."
    )
    description: str = Field(
        description="2-3 detailed sentences explaining the data inputs, AI mechanism, and business workflow."
    )
    automation_level: str = Field(
        description="Full Automation or Semi-Automated, specifying exact financial or operational approval thresholds."
    )


class RiskItem(BaseModel):
    title: str = Field(
        description="Concise, descriptive title of the risk."
    )
    description: str = Field(
        description="Detailed 2-3 sentence explanation of how the failure occurs and its real-world consequences."
    )
    likelihood: str = Field(
        description="Low, Medium, or High."
    )
    impact: str = Field(
        description="Low, Medium, or High."
    )
    affected_operation: str = Field(
        description="Specific department, system, or workflow impacted."
    )


class MitigationItem(BaseModel):
    risk_title: str = Field(
        description="Exact title of the corresponding risk."
    )
    reduction_prevention: str = Field(
        description="Detailed policy, rule-based filter, or operational control that prevents or reduces the risk."
    )
    technical_safeguards: str = Field(
        description="Specific technical guardrails such as confidence thresholds, access controls, anomaly alerts, validation, or RAG grounding."
    )
    human_intervention: str = Field(
        description="Exact trigger conditions requiring human-in-the-loop review or sign-off."
    )


class Task1EcommerceOutput(BaseModel):
    feasibility_analysis: str = Field(
        description=(
            "Two rich paragraphs (120-180 words total) analyzing why medium-criticality e-commerce tasks "
            "are feasible to automate, how they differ from low/high criticality tasks, and why a "
            "Human-in-the-Loop (HITL) hybrid model is essential for safety."
        )
    )
    examples: List[EcommerceExample] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 detailed, practical e-commerce automation examples."
    )
    risks: List[RiskItem] = Field(
        min_length=3,
        max_length=3,
        description="Exactly 3 major operational, algorithmic, or security risks."
    )
    mitigations: List[MitigationItem] = Field(
        min_length=3,
        max_length=3,
        description="Exactly 3 structured mitigation plans matching each risk."
    )
    final_conclusion: str = Field(
        description="A strong, cohesive concluding paragraph (70-100 words) summarizing safe hybrid e-commerce automation."
    )


class DetailedBullet(BaseModel):
    heading: str = Field(
        description="Bold headline summarizing the point in 3-6 words."
    )
    explanation: str = Field(
        description="2-3 thorough sentences explaining the mechanism, real-world example, and practical impact."
    )


class Task2MedicalOutput(BaseModel):
    is_possible_and_safe: str = Field(
        description=(
            "Two comprehensive paragraphs (130-180 words total) distinguishing between automating administrative/"
            "decision-support tasks (feasible) versus autonomous clinical diagnosis/treatment (unsafe without physician sign-off)."
        )
    )
    pros: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 detailed pros of AI automation in the medical domain."
    )
    cons: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 detailed cons of AI automation in the medical domain."
    )
    risks: List[RiskItem] = Field(
        min_length=3,
        max_length=3,
        description="Exactly 3 critical patient-safety, privacy, or liability risks."
    )
    mitigations: List[MitigationItem] = Field(
        min_length=3,
        max_length=3,
        description="Exactly 3 clinical, regulatory, and technical mitigation strategies."
    )
    final_conclusion: str = Field(
        description="A clear concluding paragraph (70-100 words) summarizing clinician-in-the-loop governance."
    )


class Task3QuantumOutput(BaseModel):
    introduction: str = Field(
        description="Two detailed paragraphs explaining AI and Quantum Computing fundamentals and why quantum computers are specialized accelerators rather than general-purpose CPU/GPU replacements."
    )
    low_criticality_feasibility: str = Field(
        description="Detailed paragraph explaining classical AI dominance in low-criticality tasks and why quantum computing is currently impractical."
    )
    medium_criticality_feasibility: str = Field(
        description="Detailed paragraph comparing classical AI and hybrid quantum approaches for medium-criticality applications such as logistics and routing."
    )
    high_criticality_feasibility: str = Field(
        description="Detailed paragraph explaining high-criticality applications, safety concerns, cryptography, molecular simulation, and current quantum hardware limitations."
    )
    ai_comparison_points: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 detailed comparison points describing classical AI technology."
    )
    quantum_comparison_points: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 detailed comparison points describing quantum computing technology."
    )
    risks: List[RiskItem] = Field(
        min_length=3,
        max_length=3,
        description="Exactly 3 major technical, operational, security, or safety risks associated with quantum computing and hybrid AI systems."
    )
    mitigations: List[MitigationItem] = Field(
        min_length=3,
        max_length=3,
        description="Exactly 3 mitigation plans corresponding to the identified quantum computing risks, including technical safeguards and human oversight."
    )
    final_conclusion: str = Field(
        description="Concluding paragraph explaining how quantum computing complements rather than replaces classical AI."
    )
