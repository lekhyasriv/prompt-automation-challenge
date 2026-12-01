
from typing import List
from pydantic import BaseModel, Field


# Common schemas

class DetailedBullet(BaseModel):
    heading: str = Field(
        description="A short heading describing the point."
    )
    explanation: str = Field(
        description="A detailed explanation with a practical example."
    )


class RiskItem(BaseModel):
    title: str = Field(
        description="Name of the identified risk."
    )
    description: str = Field(
        description="Explain the risk and its possible consequences."
    )
    likelihood: str = Field(
        description="Likelihood: Low, Medium, or High."
    )
    impact: str = Field(
        description="Impact: Low, Medium, or High."
    )
    affected_operation: str = Field(
        description="The business or operational area affected."
    )


class MitigationItem(BaseModel):
    risk_title: str = Field(
        description="Title of the risk being addressed."
    )
    mitigation: str = Field(
        description="How the risk can be reduced or prevented."
    )
    safeguards: str = Field(
        description="Technical or operational safeguards."
    )
    human_intervention: str = Field(
        description="When human intervention is required."
    )


# Task 1: E-commerce

class EcommerceExample(BaseModel):
    title: str
    description: str
    automation_level: str = Field(
        description="Full Automation or Semi-Automated."
    )


class Task1EcommerceOutput(BaseModel):
    feasibility_analysis: str

    examples: List[EcommerceExample] = Field(
        min_length=5,
        max_length=5
    )

    risks: List[RiskItem] = Field(
        min_length=3,
        max_length=3
    )

    mitigations: List[MitigationItem] = Field(
        min_length=3,
        max_length=3
    )

    final_conclusion: str


# Task 2: Medical

class Task2MedicalOutput(BaseModel):
    feasibility_analysis: str

    advantages: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5
    )

    disadvantages: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5
    )

    risks: List[RiskItem] = Field(
        min_length=3,
        max_length=3
    )

    mitigations: List[MitigationItem] = Field(
        min_length=3,
        max_length=3
    )

    final_conclusion: str


# Task 3: Quantum Computing

class Task3QuantumOutput(BaseModel):
    introduction: str

    low_criticality_points: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5
    )

    medium_criticality_points: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5
    )

    high_criticality_points: List[DetailedBullet] = Field(
        min_length=5,
        max_length=5
    )

    risks_and_challenges: List[DetailedBullet] = Field(
        min_length=3,
        max_length=3
    )

    final_conclusion: str
