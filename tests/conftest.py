import pytest
from langchain_core.runnables import RunnableLambda

from src.schemas import (
    DetailedBullet,
    EcommerceExample,
    MitigationItem,
    RiskItem,
    Task1EcommerceOutput,
    Task2MedicalOutput,
    Task3QuantumOutput,
)


@pytest.fixture
def mock_t1_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task1EcommerceOutput(
            feasibility_analysis="AI automation is highly feasible with Human-in-the-Loop guardrails.",
            examples=[
                EcommerceExample(
                    title=f"Example {i} (Full Automation)",
                    description="Detailed e-commerce workflow description.",
                    automation_level="Full Automation",
                )
                for i in range(1, 6)
            ],
            risks=[
                RiskItem(
                    title=f"Risk {i}",
                    description="Detailed risk description.",
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Operations",
                )
                for i in range(1, 4)
            ],
            mitigations=[
                MitigationItem(
                    risk_title=f"Risk {i}",
                    reduction_prevention="Policy control",
                    technical_safeguards="Automated guardrail",
                    human_intervention="Human review trigger",
                )
                for i in range(1, 4)
            ],
            final_conclusion="Hybrid operating model ensures safe e-commerce automation.",
        )
    )


@pytest.fixture
def mock_t2_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task2MedicalOutput(
            is_possible_and_safe="Safe for clinician decision support; unsafe for autonomous diagnosis.",
            pros=[
                DetailedBullet(heading=f"Pro {i}", explanation="Detailed clinical benefit.")
                for i in range(1, 6)
            ],
            cons=[
                DetailedBullet(heading=f"Con {i}", explanation="Detailed clinical limitation.")
                for i in range(1, 6)
            ],
            risks=[
                RiskItem(
                    title=f"Risk {i}",
                    description="Detailed clinical risk description.",
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Clinical Care",
                )
                for i in range(1, 4)
            ],
            mitigations=[
                MitigationItem(
                    risk_title=f"Risk {i}",
                    reduction_prevention="Regulatory policy",
                    technical_safeguards="Confidence threshold guardrail",
                    human_intervention="Mandatory physician sign-off",
                )
                for i in range(1, 4)
            ],
            final_conclusion="Clinician-in-the-loop governance ensures safe medical AI deployment.",
        )
    )



@pytest.fixture
def mock_t3_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task3QuantumOutput(
            introduction="AI and quantum computing solve different computational problems.",
            low_criticality_feasibility="Classical AI dominates low-criticality tasks.",
            medium_criticality_feasibility="Hybrid quantum optimization may help with selected routing problems.",
            high_criticality_feasibility="Quantum computing has potential in cryptography and molecular simulation, but current hardware has significant limitations.",
            ai_comparison_points=[
                DetailedBullet(heading=f"AI Point {i}", explanation="Classical AI characteristic.")
                for i in range(1, 6)
            ],
            quantum_comparison_points=[
                DetailedBullet(heading=f"Quantum Point {i}", explanation="Quantum computing characteristic.")
                for i in range(1, 6)
            ],
            risks=[
                RiskItem(
                    title="Quantum Hardware Errors",
                    description="Noise and decoherence can cause unreliable computational results.",
                    likelihood="High",
                    impact="High",
                    affected_operation="Quantum computation"
                ),
                RiskItem(
                    title="Data Security Exposure",
                    description="Future quantum capabilities may threaten current public-key cryptographic systems.",
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Cybersecurity"
                ),
                RiskItem(
                    title="Unverified Performance Claims",
                    description="Unproven quantum advantages may lead to costly and unsuitable deployments.",
                    likelihood="Medium",
                    impact="Medium",
                    affected_operation="Technology investment"
                ),
            ],
            mitigations=[
                MitigationItem(
                    risk_title="Quantum Hardware Errors",
                    reduction_prevention="Validate quantum results against reliable classical methods.",
                    technical_safeguards="Use error mitigation and repeated circuit measurements.",
                    human_intervention="Require expert review before using results in critical decisions."
                ),
                MitigationItem(
                    risk_title="Data Security Exposure",
                    reduction_prevention="Plan migration to post-quantum cryptographic standards.",
                    technical_safeguards="Use approved post-quantum algorithms and audit cryptographic systems.",
                    human_intervention="Require security-team approval for cryptographic changes."
                ),
                MitigationItem(
                    risk_title="Unverified Performance Claims",
                    reduction_prevention="Benchmark quantum solutions against classical alternatives.",
                    technical_safeguards="Use reproducible benchmarks and independent validation.",
                    human_intervention="Require technical and financial review before deployment."
                ),
            ],
            final_conclusion="Quantum computing may complement classical AI rather than replace it."
        )
    )