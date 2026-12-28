class ResponsePlanningAgent:

    def __init__(self):
        self.agent_name = "Response Planning Agent"

    def plan(self, risk_report):

        if not isinstance(risk_report, dict):
            raise ValueError("Invalid risk assessment report.")

        if risk_report.get("status") != "risk_assessment_completed":
            raise ValueError("Risk assessment is incomplete.")

        assessments = risk_report.get("risk_assessments", [])

        if not assessments:
            raise ValueError("No risk assessments available.")

        response_plans = []

        for assessment in assessments:

            risk_level = assessment.get("risk_level")
            risk_score = assessment.get("risk_score")

            if risk_level not in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]:
                raise ValueError("Invalid risk level.")

            if (
                not isinstance(risk_score, (int, float))
                or isinstance(risk_score, bool)
                or not 0 <= risk_score <= 100
            ):
                raise ValueError("Risk score must be between 0 and 100.")

            actions = []

            # LOW RISK RESPONSE

            if risk_level == "LOW":

                actions.append({
                    "action": "Continue Telemetry Monitoring",
                    "reason": (
                        "The current evidence indicates relatively "
                        "low operational risk."
                    ),
                    "description": (
                        "Continue monitoring the affected telemetry "
                        "channel for unusual behaviour."
                    ),
                    "expected_outcome": (
                        "Identify whether telemetry returns "
                        "to its normal operating pattern."
                    ),
                    "priority": "LOW",
                    "reversible": True,
                    "safety_checks": [
                        "Verify telemetry monitoring availability.",
                        "Preserve existing telemetry records."
                    ]
                })

            # MEDIUM RISK RESPONSE

            elif risk_level == "MEDIUM":

                actions.extend([

                    {
                        "action": "Increase Telemetry Monitoring",
                        "reason": (
                            "Additional monitoring is needed to "
                            "understand the unusual behaviour."
                        ),
                        "description": (
                            "Recommend closer observation of the "
                            "affected telemetry channel."
                        ),
                        "expected_outcome": (
                            "Collect additional readings to determine "
                            "whether the anomaly continues."
                        ),
                        "priority": "MEDIUM",
                        "reversible": True,
                        "safety_checks": [
                            "Check monitoring resource availability.",
                            "Ensure normal telemetry collection continues."
                        ]
                    },

                    {
                        "action": "Collect Supporting Evidence",
                        "reason": (
                            "The available evidence is insufficient "
                            "to establish the underlying cause."
                        ),
                        "description": (
                            "Collect historical readings, related "
                            "telemetry and investigation records."
                        ),
                        "expected_outcome": (
                            "Provide additional information for "
                            "threat investigation."
                        ),
                        "priority": "MEDIUM",
                        "reversible": True,
                        "safety_checks": [
                            "Verify the integrity of collected records.",
                            "Preserve original telemetry data."
                        ]
                    }

                ])

            # HIGH RISK RESPONSE

            elif risk_level == "HIGH":

                actions.extend([

                    {
                        "action": "Escalate Security Investigation",
                        "reason": (
                            "The investigation identified behaviour "
                            "requiring urgent security review."
                        ),
                        "description": (
                            "Forward the incident for additional "
                            "security investigation."
                        ),
                        "expected_outcome": (
                            "Obtain a more detailed assessment "
                            "of the suspicious activity."
                        ),
                        "priority": "HIGH",
                        "reversible": True,
                        "safety_checks": [
                            "Verify incident information.",
                            "Preserve investigation evidence."
                        ]
                    },

                    {
                        "action": "Perform Cross-Channel Analysis",
                        "reason": (
                            "Related telemetry channels may provide "
                            "additional evidence."
                        ),
                        "description": (
                            "Compare the affected channel with other "
                            "related telemetry channels."
                        ),
                        "expected_outcome": (
                            "Identify correlated anomalies or "
                            "independent sensor failures."
                        ),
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
                        "reason": (
                            "Investigation records must remain "
                            "available for further examination."
                        ),
                        "description": (
                            "Preserve relevant telemetry, anomaly "
                            "records and investigation findings."
                        ),
                        "expected_outcome": (
                            "Maintain reliable records for incident "
                            "analysis and auditing."
                        ),
                        "priority": "HIGH",
                        "reversible": True,
                        "safety_checks": [
                            "Verify evidence integrity.",
                            "Maintain original data.",
                            "Record evidence collection details."
                        ]
                    }

                ])

            # CRITICAL RISK RESPONSE

            elif risk_level == "CRITICAL":

                actions.extend([

                    {
                        "action": "Immediate Security Escalation",
                        "reason": (
                            "The assessed risk requires immediate "
                            "human security review."
                        ),
                        "description": (
                            "Flag the incident for urgent review "
                            "by responsible security personnel."
                        ),
                        "expected_outcome": (
                            "Ensure that the incident receives "
                            "immediate attention."
                        ),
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
                        "reason": (
                            "Independent verification is needed "
                            "to examine suspicious telemetry."
                        ),
                        "description": (
                            "Compare affected telemetry with "
                            "independent available data sources."
                        ),
                        "expected_outcome": (
                            "Identify possible inconsistencies "
                            "in telemetry information."
                        ),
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
                        "reason": (
                            "Critical incident records must be "
                            "protected from accidental modification."
                        ),
                        "description": (
                            "Preserve telemetry records, anomaly "
                            "evidence and investigation results."
                        ),
                        "expected_outcome": (
                            "Maintain reliable evidence for "
                            "incident investigation."
                        ),
                        "priority": "CRITICAL",
                        "reversible": True,
                        "safety_checks": [
                            "Verify evidence integrity.",
                            "Maintain original records.",
                            "Record preservation details."
                        ]
                    }

                ])

            response_plans.append({

                "channel_id": assessment["channel_id"],

                "spacecraft": assessment["spacecraft"],

                "sequence_number": assessment["sequence_number"],

                "risk_score": risk_score,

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