class RiskAssessmentAgent:

    def __init__(self):
        self.agent_name = "Risk Assessment Agent"

    def assess(self, investigation_report):

        if not isinstance(investigation_report, dict):
            raise ValueError("Invalid investigation report.")

        if investigation_report.get("status") != "investigation_completed":
            raise ValueError("Investigation is incomplete.")

        results = investigation_report.get(
            "investigation_results", []
        )

        if not results:
            raise ValueError("No investigation results available.")

        assessments = []

        for result in results:

            outcome = result.get("investigation_outcome")
            indicators = result.get("indicators", [])
            causes = result.get("possible_causes", [])
            z_score = result.get("z_score")

            score = 0
            reasons = []

            # 1. Statistical deviation assessment

            if z_score is not None:

                if z_score >= 6:
                    score += 40
                    reasons.append(
                        "Extremely unusual statistical deviation."
                    )

                elif z_score >= 3:
                    score += 25
                    reasons.append(
                        "Significant statistical deviation."
                    )

                else:
                    reasons.append(
                        "Statistical deviation is below the "
                        "configured investigation threshold."
                    )

            # 2. Investigation outcome

            if outcome == "requires_security_investigation":

                score += 10

                reasons.append(
                    "Investigation identified behaviour "
                    "requiring additional security review."
                )

            elif outcome == "persistent_anomaly_requires_investigation":

                score += 15

                reasons.append(
                    "Persistent anomalous behaviour detected."
                )

            elif outcome == "sensor_fault_candidate":

                score += 10

                reasons.append(
                    "Possible sensor fault requires examination."
                )

            elif outcome == "inconclusive":

                reasons.append(
                    "Available evidence is insufficient "
                    "for a definitive conclusion."
                )

            # 3. Additional anomaly indicators

            if "Persistent anomalous interval" in indicators:

                score += 10

                reasons.append(
                    "Anomaly persists across an extended interval."
                )

            if "Constant anomaly interval" in indicators:

                score += 10

                reasons.append(
                    "Telemetry values remain constant "
                    "during the anomalous interval."
                )

            # Reconstruction error availability alone
            # does not increase risk. Its magnitude needs
            # model-specific calibration.

            if "LSTM reconstruction error available" in indicators:

                reasons.append(
                    "LSTM reconstruction error is available "
                    "for further analysis."
                )

            score = min(score, 100)

            # 4. Determine risk level

            if score >= 80:

                risk_level = "CRITICAL"
                priority = "IMMEDIATE"

            elif score >= 60:

                risk_level = "HIGH"
                priority = "URGENT"

            elif score >= 35:

                risk_level = "MEDIUM"
                priority = "PRIORITIZED"

            else:

                risk_level = "LOW"
                priority = "MONITOR"

            # 5. Operational attention

            if risk_level in ["CRITICAL", "HIGH"]:

                attention = "Immediate human review recommended."

            elif risk_level == "MEDIUM":

                attention = "Further investigation recommended."

            else:

                attention = "Continue telemetry monitoring."

            assessments.append({

                "channel_id": result["channel_id"],

                "spacecraft": result["spacecraft"],

                "sequence_number": result["sequence_number"],

                "risk_score": score,

                "risk_level": risk_level,

                "priority": priority,

                "z_score": z_score,

                "assessment_reasons": reasons,

                "possible_causes": causes,

                "confirmed_cyberattack": result.get(
                    "confirmed_cyberattack", False
                ),

                "operational_attention": attention,

                "requires_safety_validation": True

            })

        return {

            "agent": self.agent_name,

            "channel_id": investigation_report["channel_id"],

            "spacecraft": investigation_report["spacecraft"],

            "assessed_anomalies": len(assessments),

            "risk_assessments": assessments,

            "status": "risk_assessment_completed"

        }