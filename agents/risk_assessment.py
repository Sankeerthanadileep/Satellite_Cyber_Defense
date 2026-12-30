import math
from numbers import Real


class RiskAssessmentAgent:

    def __init__(self):
        self.agent_name = "Risk Assessment Agent"

    @staticmethod
    def _validate_number(value, field_name):

        if isinstance(value, bool) or not isinstance(value, Real):
            raise ValueError(
                f"{field_name} must be a valid numeric value."
            )

        if not math.isfinite(float(value)):
            raise ValueError(
                f"{field_name} must be finite."
            )

        return float(value)

    def assess(self, investigation_report):

        if not isinstance(investigation_report, dict):
            raise ValueError("Invalid investigation report.")

        if investigation_report.get("status") != "investigation_completed":
            raise ValueError("Investigation is incomplete.")

        if not investigation_report.get("channel_id"):
            raise ValueError("Missing channel ID.")

        if not investigation_report.get("spacecraft"):
            raise ValueError("Missing spacecraft information.")

        results = investigation_report.get(
            "investigation_results"
        )

        if not isinstance(results, list) or not results:
            raise ValueError("No investigation results available.")

        assessments = []

        for result in results:

            if not isinstance(result, dict):
                raise ValueError("Invalid investigation result.")

            required_fields = [
                "channel_id",
                "spacecraft",
                "sequence_number",
                "investigation_outcome",
                "indicators",
                "possible_causes"
            ]

            for field in required_fields:

                if field not in result:
                    raise ValueError(
                        f"Missing investigation field: {field}"
                    )

            outcome = result["investigation_outcome"]
            indicators = result["indicators"]
            causes = result["possible_causes"]

            if not isinstance(outcome, str) or not outcome:
                raise ValueError("Invalid investigation outcome.")

            if not isinstance(indicators, list):
                raise ValueError("Indicators must be a list.")

            if not all(
                isinstance(item, str) for item in indicators
            ):
                raise ValueError("Invalid anomaly indicators.")

            if not isinstance(causes, list):
                raise ValueError("Possible causes must be a list.")

            if not all(
                isinstance(item, str) for item in causes
            ):
                raise ValueError("Invalid possible causes.")

            sequence_number = result["sequence_number"]

            if (
                isinstance(sequence_number, bool)
                or not isinstance(sequence_number, int)
                or sequence_number < 1
            ):
                raise ValueError("Invalid sequence number.")

            z_score = result.get("z_score")

            if z_score is not None:

                z_score = self._validate_number(
                    z_score,
                    "Z-score"
                )

                if z_score < 0:
                    raise ValueError("Z-score cannot be negative.")

            confirmed = result.get(
                "confirmed_cyberattack",
                False
            )

            if not isinstance(confirmed, bool):
                raise ValueError(
                    "confirmed_cyberattack must be boolean."
                )

            # ----------------------------------------
            # 1. Initialize transparent risk scoring
            # ----------------------------------------

            score = 0

            score_breakdown = {
                "statistical_deviation": 0,
                "persistent_anomaly": 0,
                "security_investigation": 0,
                "sensor_fault_candidate": 0,
                "constant_anomaly": 0
            }

            reasons = []

            # ----------------------------------------
            # 2. Statistical deviation assessment
            # ----------------------------------------

            if z_score is not None:

                if z_score >= 6:

                    score_breakdown[
                        "statistical_deviation"
                    ] = 40

                    reasons.append(
                        "Extremely unusual statistical deviation."
                    )

                elif z_score >= 3:

                    score_breakdown[
                        "statistical_deviation"
                    ] = 25

                    reasons.append(
                        "Significant statistical deviation."
                    )

                else:

                    reasons.append(
                        "Statistical deviation is below the "
                        "configured investigation threshold."
                    )

            # ----------------------------------------
            # 3. Investigation outcome assessment
            # ----------------------------------------

            persistent_detected = (
                outcome == "persistent_anomaly_requires_investigation"
                or "Persistent anomalous interval" in indicators
            )

            if persistent_detected:

                # Persistence is counted only once,
                # even if both the outcome and indicator
                # describe the same observation.

                score_breakdown[
                    "persistent_anomaly"
                ] = 20

                reasons.append(
                    "Persistent anomalous behaviour detected."
                )

            elif outcome == "requires_security_investigation":

                score_breakdown[
                    "security_investigation"
                ] = 10

                reasons.append(
                    "Additional security investigation is required."
                )

            elif outcome == "sensor_fault_candidate":

                score_breakdown[
                    "sensor_fault_candidate"
                ] = 10

                reasons.append(
                    "Possible sensor fault requires examination."
                )

            elif outcome == "inconclusive":

                reasons.append(
                    "Available evidence is insufficient "
                    "for a definitive conclusion."
                )

            # ----------------------------------------
            # 4. Additional independent indicators
            # ----------------------------------------

            if "Constant anomaly interval" in indicators:

                score_breakdown[
                    "constant_anomaly"
                ] = 15

                reasons.append(
                    "Telemetry values remain constant "
                    "during the anomalous interval."
                )

            # Reconstruction error availability alone
            # does not increase risk. Its magnitude requires
            # model-specific calibration.

            if "LSTM reconstruction error available" in indicators:

                reasons.append(
                    "LSTM reconstruction error is available "
                    "for further analysis."
                )

            # ----------------------------------------
            # 5. Calculate final risk score
            # ----------------------------------------

            score = min(
                sum(score_breakdown.values()),
                100
            )

            # ----------------------------------------
            # 6. Determine risk level and priority
            # ----------------------------------------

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

            # ----------------------------------------
            # 7. Determine operational attention
            # ----------------------------------------

            if risk_level in ["CRITICAL", "HIGH"]:

                attention = (
                    "Immediate human review recommended."
                )

            elif risk_level == "MEDIUM":

                attention = (
                    "Further investigation recommended."
                )

            else:

                attention = (
                    "Continue telemetry monitoring."
                )

            # ----------------------------------------
            # 8. Store assessment
            # ----------------------------------------

            assessments.append({

                "channel_id": result["channel_id"],

                "spacecraft": result["spacecraft"],

                "sequence_number": sequence_number,

                "risk_score": score,

                "risk_level": risk_level,

                "priority": priority,

                "z_score": z_score,

                "score_breakdown": score_breakdown,

                "assessment_reasons": reasons,

                "possible_causes": causes,

                "confirmed_cyberattack": confirmed,

                "operational_attention": attention,

                "requires_safety_validation": True

            })

        # --------------------------------------------
        # 9. Return risk assessment report
        # --------------------------------------------

        return {

            "agent": self.agent_name,

            "channel_id": investigation_report["channel_id"],

            "spacecraft": investigation_report["spacecraft"],

            "assessed_anomalies": len(assessments),

            "risk_assessments": assessments,

            "status": "risk_assessment_completed"

        }