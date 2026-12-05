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
            feasibility_analysis=(
                "Medium-criticality e-commerce operations are suitable for AI automation "
                "because they involve high-volume, repetitive workflows supported by "
                "structured transaction data, customer histories, and inventory records. "
                "Recommendation engines can analyze browsing patterns and purchase history, "
                "while forecasting models can identify demand trends and support inventory "
                "planning. These systems can improve response times, reduce repetitive work, "
                "and help businesses make more consistent operational decisions. However, "
                "their recommendations must be monitored for accuracy and unexpected behavior. "
                "Unlike low-criticality activities, which may require minimal oversight, "
                "medium-criticality workflows can affect customer transactions and business "
                "operations. A hybrid model is therefore more appropriate than unrestricted automation.\n\n"
                "Human-in-the-Loop controls are particularly important when automated systems "
                "encounter unusual transactions, uncertain predictions, high-value orders, or "
                "potential fraud. Routine recommendations and inventory alerts can be processed "
                "automatically within approved limits, while refunds, pricing exceptions, and "
                "suspicious account activity should be escalated for human review. Businesses "
                "should combine role-based access, transaction limits, audit logs, and continuous "
                "performance monitoring. This approach preserves the efficiency of automation "
                "while ensuring that employees retain responsibility for consequential decisions."
            ),
            examples=[
                EcommerceExample(
                    title="Personalized Product Recommendations (Full Automation)",
                    description=(
                        "The recommendation engine analyzes browsing history, previous purchases, "
                        "product ratings, and customer preferences to identify relevant products. "
                        "Machine-learning ranking models generate personalized recommendations "
                        "that are displayed automatically on product pages and in customer emails."
                    ),
                    automation_level=(
                        "Full Automation for product ranking and recommendations within "
                        "approved catalog and advertising policies."
                    ),
                ),
                EcommerceExample(
                    title="Inventory Demand Forecasting (Full Automation)",
                    description=(
                        "Forecasting models process historical sales, seasonal patterns, current "
                        "inventory levels, and promotional calendars to estimate future demand. "
                        "The system generates replenishment forecasts and routine stock alerts "
                        "that are integrated with inventory management workflows."
                    ),
                    automation_level=(
                        "Full Automation for demand predictions and routine stock alerts; "
                        "large procurement commitments require approval."
                    ),
                ),
                EcommerceExample(
                    title="Customer Support Ticket Classification (Full Automation)",
                    description=(
                        "Natural language processing analyzes incoming customer messages, "
                        "identifies their intent, and categorizes requests such as delivery "
                        "updates, returns, and product questions. The system automatically "
                        "routes tickets to the appropriate support queue and prioritizes urgent cases."
                    ),
                    automation_level=(
                        "Full Automation for classification and routing; sensitive complaints "
                        "and unresolved cases are escalated to support staff."
                    ),
                ),
                EcommerceExample(
                    title="Automated Return Eligibility Assessment (Semi-Automated)",
                    description=(
                        "The system evaluates order records, purchase dates, product categories, "
                        "and documented return policies to determine whether a request meets "
                        "standard eligibility conditions. Routine cases receive an automated "
                        "recommendation, while damaged products, disputed claims, and policy "
                        "exceptions are forwarded to an employee."
                    ),
                    automation_level=(
                        "Semi-Automated; routine eligible returns may be approved within "
                        "configured refund limits, while exceptions and high-value refunds "
                        "require human authorization."
                    ),
                ),
                EcommerceExample(
                    title="Suspicious Transaction Detection (Semi-Automated)",
                    description=(
                        "Anomaly-detection models examine transaction frequency, device "
                        "information, payment patterns, and unusual account activity to identify "
                        "potential fraud. High-risk transactions are flagged for investigation "
                        "rather than being automatically treated as confirmed fraudulent activity."
                    ),
                    automation_level=(
                        "Semi-Automated; risk scoring and alerts are generated automatically, "
                        "while account restrictions and disputed transactions require human review."
                    ),
                ),
            ],
            risks=[
                RiskItem(
                    title="Biased Recommendation Algorithms",
                    description=(
                        "Recommendation models trained on incomplete or historically biased "
                        "customer data may repeatedly favor certain products or customer groups. "
                        "This can reduce product visibility, create unfair personalization, "
                        "and negatively affect customer trust and sales opportunities."
                    ),
                    likelihood="Medium",
                    impact="Medium",
                    affected_operation="Product Discovery and Customer Experience",
                ),
                RiskItem(
                    title="Fraud Detection False Positives",
                    description=(
                        "Anomaly-detection systems may incorrectly classify legitimate purchases "
                        "as suspicious when customers change devices, locations, or purchasing "
                        "patterns. Excessive false alerts can delay genuine orders, frustrate "
                        "customers, and increase the workload of fraud investigation teams."
                    ),
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Payment Processing and Fraud Management",
                ),
                RiskItem(
                    title="Customer Data Exposure",
                    description=(
                        "Recommendation and personalization systems process sensitive customer "
                        "information, including purchase histories and account activity. Weak "
                        "access controls or insecure integrations could expose this information "
                        "and lead to privacy violations, regulatory consequences, and reputational damage."
                    ),
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Customer Data and Information Security",
                ),
            ],
            mitigations=[
                MitigationItem(
                    risk_title="Biased Recommendation Algorithms",
                    reduction_prevention=(
                        "Review training datasets for representation gaps and establish "
                        "documented fairness requirements for product recommendation policies. "
                        "Periodically assess whether recommendation outcomes systematically "
                        "disadvantage particular customer groups or product categories."
                    ),
                    technical_safeguards=(
                        "Use recommendation evaluation metrics, dataset quality checks, "
                        "model monitoring, and automated alerts when ranking distributions "
                        "change unexpectedly."
                    ),
                    human_intervention=(
                        "Require product and data teams to review significant recommendation "
                        "bias alerts, unexplained ranking changes, and customer complaints."
                    ),
                ),
                MitigationItem(
                    risk_title="Fraud Detection False Positives",
                    reduction_prevention=(
                        "Define documented risk thresholds and distinguish between suspicious "
                        "activity indicators and confirmed fraud. Establish an escalation policy "
                        "that prevents legitimate customers from being permanently restricted "
                        "solely on the basis of an automated prediction."
                    ),
                    technical_safeguards=(
                        "Monitor precision, recall, false-positive rates, and model drift. "
                        "Maintain transaction audit logs and provide secure review workflows "
                        "for flagged purchases."
                    ),
                    human_intervention=(
                        "Require fraud analysts to review high-impact account restrictions, "
                        "disputed transactions, and cases where model confidence is insufficient."
                    ),
                ),
                MitigationItem(
                    risk_title="Customer Data Exposure",
                    reduction_prevention=(
                        "Apply data minimization, retention policies, privacy requirements, "
                        "and documented authorization procedures to all customer information "
                        "used by personalization systems."
                    ),
                    technical_safeguards=(
                        "Enforce encryption in transit and at rest, role-based access controls, "
                        "secure API authentication, and audit logging for sensitive data access."
                    ),
                    human_intervention=(
                        "Require security-team approval for privileged data access, investigate "
                        "suspected exposure incidents, and escalate confirmed breaches through "
                        "the organization's incident-response process."
                    ),
                ),
            ],
            final_conclusion=(
                "AI can substantially improve e-commerce operations by automating repetitive "
                "workflows, improving product discovery, forecasting demand, and supporting "
                "fraud detection. However, automation should operate within clearly defined "
                "business policies, security controls, and financial approval limits. A "
                "Human-in-the-Loop approach ensures that unusual transactions, customer "
                "disputes, and high-impact decisions receive appropriate attention. By "
                "combining automated efficiency with human accountability, organizations "
                "can build scalable and trustworthy e-commerce systems."
            ),
        )
    )


@pytest.fixture
def mock_t2_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task2MedicalOutput(
            is_possible_and_safe=(
                "AI automation is feasible in medical environments when applied to "
                "administrative workflows, information management, and clinician decision "
                "support. Systems can assist with appointment scheduling, medical record "
                "organization, clinical documentation, and the prioritization of information "
                "for professional review. Properly validated tools may help healthcare teams "
                "reduce repetitive administrative work and identify relevant information more "
                "efficiently. Nevertheless, performance depends on representative data, "
                "reliable integration, privacy safeguards, and appropriate clinical validation. "
                "Automation must not be treated as a replacement for professional judgment.\n\n"
                "Autonomous diagnosis and treatment decisions carry substantially greater "
                "patient-safety and liability risks. Incomplete records, unusual presentations, "
                "model bias, or incorrect predictions could contribute to inappropriate clinical "
                "decisions. AI-generated outputs should therefore be presented as decision-support "
                "information rather than unquestionable medical conclusions. Qualified clinicians "
                "must retain authority over diagnosis, treatment selection, and consequential "
                "patient-care decisions. Human review, documented accountability, clinical "
                "testing, and continuous monitoring are essential conditions for responsible "
                "deployment in healthcare."
            ),
            pros=[
                DetailedBullet(
                    heading="Faster Administrative Workflows",
                    explanation=(
                        "AI-assisted scheduling and documentation systems can organize "
                        "appointments, process routine forms, and reduce repetitive data-entry "
                        "work. This allows administrative teams to devote more time to patient "
                        "coordination and other essential responsibilities."
                    ),
                ),
                DetailedBullet(
                    heading="Clinical Information Organization",
                    explanation=(
                        "Natural language processing can extract relevant information from "
                        "clinical notes and organize it into searchable records. Clinicians "
                        "can use these summaries to locate documented history more efficiently, "
                        "provided the original records remain available for verification."
                    ),
                ),
                DetailedBullet(
                    heading="Decision Support Assistance",
                    explanation=(
                        "Validated decision-support tools can highlight patterns in available "
                        "clinical information and present relevant evidence for professional "
                        "consideration. These outputs can support clinical assessment without "
                        "replacing the treating clinician's judgment."
                    ),
                ),
                DetailedBullet(
                    heading="Operational Resource Planning",
                    explanation=(
                        "Predictive models can analyze historical admission rates, appointment "
                        "volumes, and resource utilization to estimate demand. Hospitals can "
                        "use these forecasts to support staffing and resource allocation decisions."
                    ),
                ),
                DetailedBullet(
                    heading="Medical Image Analysis Support",
                    explanation=(
                        "Validated image-analysis systems can highlight regions of interest in "
                        "medical images for further examination. Radiologists can use these "
                        "findings as an additional review aid while retaining responsibility "
                        "for interpreting the complete clinical context."
                    ),
                ),
            ],
            cons=[
                DetailedBullet(
                    heading="Dependence on Data Quality",
                    explanation=(
                        "Incomplete, outdated, or inconsistently recorded patient information "
                        "can reduce model reliability. Data-quality problems may produce "
                        "misleading summaries or recommendations that require additional "
                        "verification by healthcare professionals."
                    ),
                ),
                DetailedBullet(
                    heading="Algorithmic Bias Concerns",
                    explanation=(
                        "Models trained on datasets that underrepresent certain populations "
                        "may perform inconsistently across patient groups. Such disparities "
                        "can affect the reliability of decision-support outputs and require "
                        "careful validation across diverse populations."
                    ),
                ),
                DetailedBullet(
                    heading="Privacy and Security Exposure",
                    explanation=(
                        "Medical systems process highly sensitive personal information, "
                        "making unauthorized access and insecure data sharing particularly "
                        "serious concerns. Healthcare organizations must maintain strong "
                        "privacy controls and secure system integrations."
                    ),
                ),
                DetailedBullet(
                    heading="Limited Clinical Context",
                    explanation=(
                        "Automated systems may not fully interpret patient history, "
                        "coexisting conditions, unusual symptoms, or contextual information. "
                        "A seemingly relevant output may therefore be inappropriate when "
                        "considered outside its original clinical context."
                    ),
                ),
                DetailedBullet(
                    heading="Accountability Challenges",
                    explanation=(
                        "When AI-supported recommendations contribute to an adverse outcome, "
                        "responsibility may involve healthcare professionals, software "
                        "developers, and deploying organizations. Clear governance and "
                        "documented decision-making procedures are necessary."
                    ),
                ),
            ],
            risks=[
                RiskItem(
                    title="Incorrect Clinical Recommendations",
                    description=(
                        "A model may produce an inaccurate recommendation because of incomplete "
                        "patient records, misleading inputs, or limitations in its training data. "
                        "If the output is accepted without professional verification, it could "
                        "contribute to delayed assessment or inappropriate patient care."
                    ),
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Clinical Decision Support and Patient Care",
                ),
                RiskItem(
                    title="Unauthorized Patient Data Access",
                    description=(
                        "Weak authentication, excessive user permissions, or insecure data "
                        "integrations may expose confidential medical records. Such incidents "
                        "can compromise patient privacy and create regulatory and organizational "
                        "consequences."
                    ),
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Electronic Health Records and Patient Privacy",
                ),
                RiskItem(
                    title="Biased Model Performance",
                    description=(
                        "A clinical model may produce less reliable outputs for populations "
                        "that are inadequately represented in its training and validation data. "
                        "Unidentified performance disparities can lead to unequal quality of "
                        "decision support across patient groups."
                    ),
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Clinical Assessment and Healthcare Quality",
                ),
            ],
            mitigations=[
                MitigationItem(
                    risk_title="Incorrect Clinical Recommendations",
                    reduction_prevention=(
                        "Establish clinical validation procedures, approved usage boundaries, "
                        "and documented protocols that distinguish decision support from "
                        "autonomous diagnosis or treatment. Require qualified professionals "
                        "to verify consequential recommendations."
                    ),
                    technical_safeguards=(
                        "Use validated clinical datasets, structured input checks, model "
                        "performance monitoring, traceable outputs, and clear uncertainty "
                        "indicators for decision-support systems."
                    ),
                    human_intervention=(
                        "Require clinician review before any AI-generated recommendation "
                        "influences diagnosis, treatment selection, or other consequential "
                        "patient-care decisions."
                    ),
                ),
                MitigationItem(
                    risk_title="Unauthorized Patient Data Access",
                    reduction_prevention=(
                        "Enforce healthcare privacy policies, data minimization, defined "
                        "retention periods, and documented authorization requirements for "
                        "accessing patient information."
                    ),
                    technical_safeguards=(
                        "Apply encryption, role-based permissions, multifactor authentication, "
                        "secure API communication, and audit trails for sensitive record access."
                    ),
                    human_intervention=(
                        "Require security and compliance teams to investigate suspicious "
                        "access patterns, review privileged permissions, and coordinate "
                        "incident response when exposure is suspected."
                    ),
                ),
                MitigationItem(
                    risk_title="Biased Model Performance",
                    reduction_prevention=(
                        "Establish representative dataset requirements and clinical evaluation "
                        "protocols that assess performance across relevant patient populations "
                        "before deployment and during subsequent reviews."
                    ),
                    technical_safeguards=(
                        "Measure subgroup performance, monitor prediction errors, evaluate "
                        "dataset drift, and maintain documented model validation results."
                    ),
                    human_intervention=(
                        "Require clinical governance teams to review significant performance "
                        "disparities, investigate safety concerns, and approve model updates "
                        "before renewed clinical use."
                    ),
                ),
            ],
            final_conclusion=(
                "AI can support healthcare organizations through administrative automation, "
                "clinical information organization, and carefully validated decision-support "
                "tools. However, the consequences of incorrect outputs make unrestricted "
                "autonomous clinical decision-making inappropriate without adequate safeguards. "
                "Responsible deployment requires strong privacy controls, representative "
                "validation data, continuous performance monitoring, and clear accountability. "
                "A clinician-in-the-loop model allows healthcare professionals to benefit from "
                "automation while retaining authority over patient diagnosis and treatment."
            ),
        )
    )


@pytest.fixture
def mock_t3_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task3QuantumOutput(
            introduction=(
                "Classical artificial intelligence uses conventional computing hardware, "
                "including CPUs and GPUs, to train models, recognize patterns, and generate "
                "predictions from data. Machine-learning techniques such as neural networks "
                "and optimization algorithms support applications ranging from image "
                "recognition to demand forecasting. Their performance depends on available "
                "data, model design, computational resources, and the quality of training "
                "and evaluation procedures.\n\n"
                "Quantum computing uses quantum-mechanical principles such as superposition "
                "and entanglement to process information through quantum bits, or qubits. "
                "Quantum algorithms may offer advantages for selected computational problems, "
                "but current hardware faces challenges involving noise, decoherence, error "
                "correction, and limited scalability. Quantum computers are specialized "
                "computational systems rather than general-purpose replacements for CPUs or "
                "GPUs. In practical deployments, classical systems remain essential for "
                "control, data processing, and most AI workloads, while quantum processors "
                "may eventually serve as specialized accelerators for suitable problems."
            ),
            low_criticality_feasibility=(
                "Classical AI is generally the practical choice for low-criticality tasks "
                "such as product recommendations, email classification, and routine demand "
                "forecasting. These applications can use established machine-learning "
                "frameworks, conventional processors, and readily available infrastructure. "
                "Quantum computing currently introduces additional hardware, integration, "
                "and operational complexity without a demonstrated advantage for most such "
                "workloads. Its use would therefore be difficult to justify economically or "
                "technically when classical solutions already provide efficient results."
            ),
            medium_criticality_feasibility=(
                "Medium-criticality applications such as logistics planning, delivery routing, "
                "and resource scheduling involve optimization problems that can become "
                "computationally challenging as the number of variables increases. Classical "
                "optimization and AI techniques remain established approaches for these "
                "workloads. Hybrid quantum-classical methods may offer research opportunities "
                "for selected problem formulations, but their practical advantage must be "
                "demonstrated through reproducible benchmarks. Organizations should compare "
                "solution quality, execution time, infrastructure cost, and reliability "
                "before considering quantum integration into operational workflows."
            ),
            high_criticality_feasibility=(
                "High-criticality domains such as cryptography, advanced scientific research, "
                "and molecular simulation require careful assessment of correctness, security, "
                "and operational consequences. Quantum algorithms such as Shor's algorithm "
                "have important implications for certain widely used public-key cryptographic "
                "systems, motivating preparation for post-quantum cryptography. Quantum "
                "simulation may also become valuable for selected problems in chemistry and "
                "materials science. However, current devices remain constrained by noise, "
                "limited qubit quality, error-correction overhead, and scalability. Any "
                "high-impact deployment requires independent validation, established security "
                "controls, and expert oversight rather than assumptions of immediate quantum advantage."
            ),
            ai_comparison_points=[
                DetailedBullet(
                    heading="Mature Computing Infrastructure",
                    explanation=(
                        "Classical AI operates on widely available CPUs, GPUs, and cloud "
                        "computing platforms. Organizations can deploy established frameworks "
                        "and scale workloads using conventional infrastructure."
                    ),
                ),
                DetailedBullet(
                    heading="Data-Driven Learning",
                    explanation=(
                        "Machine-learning models identify statistical patterns from training "
                        "datasets and use those patterns to make predictions. For example, "
                        "demand-forecasting systems learn from historical sales and seasonal trends."
                    ),
                ),
                DetailedBullet(
                    heading="Established Deployment Methods",
                    explanation=(
                        "Classical AI benefits from mature software libraries, development "
                        "tools, monitoring systems, and production deployment practices. "
                        "This makes it suitable for many existing business applications."
                    ),
                ),
                DetailedBullet(
                    heading="Conventional Error Management",
                    explanation=(
                        "Model errors can be evaluated using established metrics such as "
                        "precision, recall, and prediction error. Developers can improve "
                        "performance through testing, retraining, and model monitoring."
                    ),
                ),
                DetailedBullet(
                    heading="Broad Application Range",
                    explanation=(
                        "Classical AI supports applications including language processing, "
                        "computer vision, recommendation systems, and predictive analytics. "
                        "These capabilities make it useful across many industries."
                    ),
                ),
            ],
            quantum_comparison_points=[
                DetailedBullet(
                    heading="Qubit-Based Processing",
                    explanation=(
                        "Quantum computers represent information using qubits that follow "
                        "quantum-mechanical principles. Unlike classical bits, qubits can "
                        "represent quantum states involving superposition."
                    ),
                ),
                DetailedBullet(
                    heading="Quantum Entanglement",
                    explanation=(
                        "Entanglement creates correlations between quantum systems that "
                        "cannot be described using independent classical states. It is an "
                        "important resource in several quantum information and computing protocols."
                    ),
                ),
                DetailedBullet(
                    heading="Specialized Algorithms",
                    explanation=(
                        "Quantum algorithms are designed for particular computational "
                        "problems rather than general-purpose processing. Shor's algorithm "
                        "is a well-known example with implications for integer factorization."
                    ),
                ),
                DetailedBullet(
                    heading="Hardware Reliability Challenges",
                    explanation=(
                        "Qubits are sensitive to environmental disturbances that can cause "
                        "decoherence and computational errors. Maintaining reliable quantum "
                        "operations requires sophisticated control and error-correction techniques."
                    ),
                ),
                DetailedBullet(
                    heading="Hybrid Computing Potential",
                    explanation=(
                        "Quantum processors may work alongside classical systems in selected "
                        "workflows. Classical computers can manage data preparation, control, "
                        "and result processing while quantum hardware handles specialized operations."
                    ),
                ),
            ],
            risks=[
                RiskItem(
                    title="Quantum Hardware Errors",
                    description=(
                        "Noise, decoherence, and imperfect quantum operations can introduce "
                        "errors into computational results. Without sufficient error mitigation "
                        "and validation, these inaccuracies may make experimental outputs "
                        "unreliable for practical applications."
                    ),
                    likelihood="High",
                    impact="High",
                    affected_operation="Quantum Computation and Result Validation",
                ),
                RiskItem(
                    title="Data Security Exposure",
                    description=(
                        "A sufficiently capable fault-tolerant quantum computer could threaten "
                        "certain public-key cryptographic systems through algorithms such as "
                        "Shor's algorithm. Organizations that fail to prepare for cryptographic "
                        "transition may face long-term confidentiality and security risks."
                    ),
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Cybersecurity and Cryptographic Infrastructure",
                ),
                RiskItem(
                    title="Unverified Performance Claims",
                    description=(
                        "Organizations may assume that quantum hardware automatically "
                        "outperforms classical systems for complex workloads. Without "
                        "reproducible comparisons, this can lead to expensive investments "
                        "in solutions that provide no measurable practical advantage."
                    ),
                    likelihood="Medium",
                    impact="Medium",
                    affected_operation="Technology Evaluation and Investment",
                ),
            ],
            mitigations=[
                MitigationItem(
                    risk_title="Quantum Hardware Errors",
                    reduction_prevention=(
                        "Define reliability requirements and validate quantum results against "
                        "trusted classical baselines. Limit operational use to applications "
                        "where experimental accuracy has been independently demonstrated."
                    ),
                    technical_safeguards=(
                        "Apply error mitigation, repeated circuit measurements, calibration "
                        "procedures, and statistical validation to identify unreliable outputs."
                    ),
                    human_intervention=(
                        "Require quantum computing specialists to review unexpected results "
                        "and approve the use of outputs in consequential scientific or "
                        "operational decisions."
                    ),
                ),
                MitigationItem(
                    risk_title="Data Security Exposure",
                    reduction_prevention=(
                        "Develop a cryptographic inventory and a migration strategy for "
                        "systems that may be vulnerable to future quantum attacks. Prioritize "
                        "long-lived sensitive information and relevant security requirements."
                    ),
                    technical_safeguards=(
                        "Evaluate approved post-quantum cryptographic standards, maintain "
                        "crypto-agility, and test secure migration procedures across systems."
                    ),
                    human_intervention=(
                        "Require security architects and governance teams to review "
                        "cryptographic migration plans and approve changes to critical "
                        "security infrastructure."
                    ),
                ),
                MitigationItem(
                    risk_title="Unverified Performance Claims",
                    reduction_prevention=(
                        "Require documented business cases and measurable success criteria "
                        "before investing in quantum solutions. Compare proposed approaches "
                        "with established classical alternatives."
                    ),
                    technical_safeguards=(
                        "Use reproducible benchmarks, independent testing, transparent "
                        "performance metrics, and cost comparisons across classical and "
                        "quantum-classical implementations."
                    ),
                    human_intervention=(
                        "Require technical reviewers and financial decision-makers to "
                        "approve major deployments only after independently verified "
                        "performance and cost assessments."
                    ),
                ),
            ],
            final_conclusion=(
                "Classical AI will continue to provide the foundation for most practical "
                "automation and machine-learning applications because of its mature hardware, "
                "software ecosystem, and broad deployment capabilities. Quantum computing "
                "offers promising possibilities for selected specialized problems, but "
                "hardware reliability, scalability, and practical advantage remain important "
                "limitations. Rather than treating the technologies as competitors, "
                "organizations should explore carefully validated hybrid approaches where "
                "they provide measurable benefits. Quantum computing is best viewed as a "
                "potential complement to classical AI, not its replacement."
            ),
        )
    )
