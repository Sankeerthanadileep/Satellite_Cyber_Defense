import math
from numbers import Real


class ResponsePlanningAgent:

    RISK_LEVELS = {
        "LOW": (0, 34),
        "MEDIUM": (35, 59),
        "HIGH": (60, 79),
        "CRITICAL": (80, 100)
    }

    def __init__(self):
        self.agent_name = "Response Planning Agent"

    @staticmethod
    def _validate_text(value, field_name):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} must be a non-empty string.")

    @staticmethod
    def _validate_score(value):
        if (
            not isinstance(value, Real)
            or isinstance(value, bool)
            or not math.isfinite(value)
            or not 0 <= value <= 100
        ):
            raise ValueError(
                "Risk score must be a finite number between 0 and 100."
            )

    def _validate_assessment(self, assessment):

        if not isinstance(assessment, dict):
            raise ValueError("Each risk assessment must be a dictionary.")

        required_fields = [
            "channel_id",
            "spacecraft",
            "sequence_number",
            "risk_score",
            "risk_level"
        ]

        for field in required_fields:
            if field not in assessment:
                raise ValueError(
                    f"Risk assessment is missing '{field}'."
                )

        self._validate_text(assessment["channel_id"], "Channel ID")
        self._validate_text(assessment["spacecraft"], "Spacecraft")

        sequence_number = assessment["sequence_number"]

        if (
            not isinstance(sequence_number, int)
            or isinstance(sequence_number, bool)
            or sequence_number <= 0
        ):
            raise ValueError("Sequence number must be a positive integer.")

        risk_score = assessment["risk_score"]
        self._validate_score(risk_score)

        risk_level = assessment["risk_level"]

        if risk_level not in self.RISK_LEVELS:
            raise ValueError("Invalid risk level.")

        minimum, maximum = self.RISK_LEVELS[risk_level]

        if not minimum <= risk_score <= maximum:
            raise ValueError(
                f"Risk score {risk_score} does not match "
                f"risk level {risk_level}."
            )

        confirmed = assessment.get("confirmed_cyberattack", False)

        if not isinstance(confirmed, bool):
            raise ValueError(
                "confirmed_cyberattack must be a boolean."
            )

    def _get_actions(self, risk_level):

        actions = {

            "LOW": [
                {
                    "action": "Continue Telemetry Monitoring",
                    "reason": "The available evidence indicates relatively low operational risk.",
                    "description": "Continue monitoring the affected telemetry channel.",
                    "expected_outcome": "Identify whether telemetry returns to its normal pattern.",
                    "priority": "LOW",
                    "reversible": True,
                    "safety_checks": [
                        "Verify telemetry monitoring availability.",
                        "Preserve existing telemetry records."
                    ]
                }
            ],

            "MEDIUM": [
                {
                    "action": "Increase Telemetry Monitoring",
                    "reason": "Additional monitoring is needed to understand unusual behaviour.",
                    "description": "Recommend closer observation of the affected telemetry channel.",
                    "expected_outcome": "Collect additional readings to determine whether the anomaly continues.",
                    "priority": "MEDIUM",
                    "reversible": True,
                    "safety_checks": [
                        "Check monitoring resource availability.",
                        "Ensure normal telemetry collection continues."
                    ]
                },
                {
                    "action": "Collect Supporting Evidence",
                    "reason": "The available evidence is insufficient to establish the underlying cause.",
                    "description": "Collect historical readings, related telemetry and investigation records.",
                    "expected_outcome": "Provide additional information for threat investigation.",
                    "priority": "MEDIUM",
                    "reversible": True,
                    "safety_checks": [
                        "Verify the integrity of collected records.",
                        "Preserve original telemetry data."
                    ]
                }
            ],

            "HIGH": [
                {
                    "action": "Escalate Security Investigation",
                    "reason": "The investigation identified behaviour requiring urgent security review.",
                    "description": "Forward the incident for additional security investigation.",
                    "expected_outcome": "Obtain a more detailed assessment of suspicious activity.",
                    "priority": "HIGH",
                    "reversible": True,
                    "safety_checks": [
                        "Verify incident information.",
                        "Preserve investigation evidence."
                    ]
                },
                {
                    "action": "Perform Cross-Channel Analysis",
                    "reason": "Related telemetry channels may provide additional evidence.",
                    "description": "Compare the affected channel with other related telemetry channels.",
                    "expected_outcome": "Identify correlated anomalies or independent sensor failures.",
                    "priority": "HIGH",
                    "reversible": True,
                    "safety_checks": [
                        "Verify channel relationships.",
                        "Check telemetry timestamps.",
                        "Avoid interrupting normal data collection."
                    ]
                },
                {
                    "action": "Preserve Investigation Evidence",
                    "reason": "Investigation records must remain available for further examination.",
                    "description": "Preserve relevant telemetry, anomaly records and investigation findings.",
                    "expected_outcome": "Maintain reliable records for incident analysis and auditing.",
                    "priority": "HIGH",
                    "reversible": True,
                    "safety_checks": [
                        "Verify evidence integrity.",
                        "Maintain original data.",
                        "Record evidence collection details."
                    ]
                }
            ],

            "CRITICAL": [
                {
                    "action": "Immediate Security Escalation",
                    "reason": "The assessed risk requires immediate human security review.",
                    "description": "Flag the incident for urgent review by responsible security personnel.",
                    "expected_outcome": "Ensure that the incident receives immediate attention.",
                    "priority": "CRITICAL",
                    "reversible": True,
                    "safety_checks": [
                        "Verify incident details.",
                        "Notify authorized personnel.",
                        "Preserve relevant evidence."
                    ]
                },
                {
                    "action": "Verify Telemetry Integrity",
                    "reason": "Independent verification is needed to examine suspicious telemetry.",
                    "description": "Compare affected telemetry with independent available data sources.",
                    "expected_outcome": "Identify possible inconsistencies in telemetry information.",
                    "priority": "CRITICAL",
                    "reversible": True,
                    "safety_checks": [
                        "Verify independent data sources.",
                        "Check timestamp consistency.",
                        "Preserve original telemetry."
                    ]
                },
                {
                    "action": "Preserve Critical Evidence",
                    "reason": "Critical incident records must be protected from accidental modification.",
                    "description": "Preserve telemetry records, anomaly evidence and investigation results.",
                    "expected_outcome": "Maintain reliable evidence for incident investigation.",
                    "priority": "CRITICAL",
                    "reversible": True,
                    "safety_checks": [
                        "Verify evidence integrity.",
                        "Maintain original records.",
                        "Record preservation details."
                    ]
                }
            ]
        }

        return actions[risk_level]

    def plan(self, risk_report):

        if not isinstance(risk_report, dict):
            raise ValueError("Invalid risk assessment report.")

        if risk_report.get("status") != "risk_assessment_completed":
            raise ValueError("Risk assessment is incomplete.")

        self._validate_text(
            risk_report.get("channel_id"),
            "Report channel ID"
        )

        self._validate_text(
            risk_report.get("spacecraft"),
            "Report spacecraft"
        )

        assessments = risk_report.get("risk_assessments")

        if not isinstance(assessments, list) or not assessments:
            raise ValueError("No valid risk assessments available.")

        response_plans = []

        for assessment in assessments:

            self._validate_assessment(assessment)

            risk_level = assessment["risk_level"]
            actions = self._get_actions(risk_level)

            response_plans.append({

                "channel_id": assessment["channel_id"],
                "spacecraft": assessment["spacecraft"],
                "sequence_number": assessment["sequence_number"],

                "risk_score": assessment["risk_score"],
                "risk_level": risk_level,

                "recommended_actions": actions,
                "action_count": len(actions),

                "human_approval_required": True,
                "requires_safety_validation": True,

                "safety_validation_status": "PENDING",
                "execution_status": "pending_safety_validation",

                "confirmed_cyberattack": assessment.get(
                    "confirmed_cyberattack", False
                )

            })

        return {

            "agent": self.agent_name,

            "channel_id": risk_report["channel_id"],
            "spacecraft": risk_report["spacecraft"],

            "planned_anomalies": len(response_plans),

            "response_plans": response_plans,

            "status": "response_planning_completed"

        }