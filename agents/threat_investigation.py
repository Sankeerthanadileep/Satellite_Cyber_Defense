import math
from numbers import Real


class ThreatInvestigationAgent:

    def __init__(
        self,
        z_score_threshold=3.0,
        persistence_threshold=100,
        baseline_std_epsilon=1e-9
    ):

        if (
            isinstance(z_score_threshold, bool)
            or not isinstance(z_score_threshold, Real)
            or not math.isfinite(z_score_threshold)
            or z_score_threshold <= 0
        ):
            raise ValueError(
                "Z-score threshold must be a positive finite number."
            )

        if (
            isinstance(persistence_threshold, bool)
            or not isinstance(persistence_threshold, int)
            or persistence_threshold <= 0
        ):
            raise ValueError(
                "Persistence threshold must be a positive integer."
            )

        if (
            isinstance(baseline_std_epsilon, bool)
            or not isinstance(baseline_std_epsilon, Real)
            or not math.isfinite(baseline_std_epsilon)
            or baseline_std_epsilon <= 0
        ):
            raise ValueError(
                "Baseline standard deviation epsilon must be positive."
            )

        self.agent_name = "Threat Investigation Agent"

        self.z_score_threshold = float(z_score_threshold)
        self.persistence_threshold = persistence_threshold
        self.baseline_std_epsilon = float(baseline_std_epsilon)

    # ==========================================
    # VALIDATE NUMERIC EVIDENCE
    # ==========================================

    @staticmethod
    def _validate_number(value, field_name, allow_none=False):

        if value is None and allow_none:
            return None

        if (
            isinstance(value, bool)
            or not isinstance(value, Real)
            or not math.isfinite(value)
        ):
            raise ValueError(
                f"Invalid numeric evidence: {field_name}"
            )

        return float(value)

    # ==========================================
    # INVESTIGATE ANOMALIES
    # ==========================================

    def investigate(self, evidence_report):

        if not isinstance(evidence_report, dict):
            raise ValueError("Invalid evidence report.")

        if evidence_report.get("status") != "evidence_collected":
            raise ValueError("Evidence collection is incomplete.")

        if not evidence_report.get("channel_id"):
            raise ValueError("Channel ID is missing.")

        if not evidence_report.get("spacecraft"):
            raise ValueError("Spacecraft information is missing.")

        evidence_list = evidence_report.get("evidence")

        if not isinstance(evidence_list, list) or not evidence_list:
            raise ValueError("No valid evidence available for investigation.")

        investigation_results = []

        for evidence in evidence_list:

            if not isinstance(evidence, dict):
                raise ValueError("Invalid evidence entry.")

            required_fields = [
                "sequence_number",
                "start_index",
                "end_index",
                "duration",
                "anomaly_class",
                "minimum",
                "maximum",
                "mean"
            ]

            for field in required_fields:
                if field not in evidence:
                    raise ValueError(
                        f"Missing evidence field: {field}"
                    )

            sequence_number = evidence["sequence_number"]
            start = evidence["start_index"]
            end = evidence["end_index"]
            duration = evidence["duration"]

            for field, value in [
                ("sequence_number", sequence_number),
                ("start_index", start),
                ("end_index", end),
                ("duration", duration)
            ]:
                if (
                    isinstance(value, bool)
                    or not isinstance(value, int)
                ):
                    raise ValueError(
                        f"Invalid evidence field: {field}"
                    )

            if (
                sequence_number <= 0
                or start < 0
                or end < start
                or duration != end - start + 1
            ):
                raise ValueError(
                    "Invalid anomaly interval information."
                )

            anomaly_class = evidence["anomaly_class"]

            if not isinstance(anomaly_class, str) or not anomaly_class.strip():
                raise ValueError("Invalid anomaly classification.")

            minimum = self._validate_number(
                evidence["minimum"], "minimum"
            )

            maximum = self._validate_number(
                evidence["maximum"], "maximum"
            )

            mean = self._validate_number(
                evidence["mean"], "mean"
            )

            baseline_mean = self._validate_number(
                evidence.get("baseline_mean"),
                "baseline_mean",
                allow_none=True
            )

            baseline_std = self._validate_number(
                evidence.get("baseline_std"),
                "baseline_std",
                allow_none=True
            )

            if minimum > maximum:
                raise ValueError(
                    "Minimum telemetry value cannot exceed maximum."
                )

            if not minimum <= mean <= maximum:
                raise ValueError(
                    "Mean telemetry value is outside the observed range."
                )

            if baseline_std is not None and baseline_std < 0:
                raise ValueError(
                    "Baseline standard deviation cannot be negative."
                )

            reconstruction_error = self._validate_number(
                evidence.get("reconstruction_error_mean"),
                "reconstruction_error_mean",
                allow_none=True
            )

            reconstruction_error_max = self._validate_number(
                evidence.get("reconstruction_error_max"),
                "reconstruction_error_max",
                allow_none=True
            )

            if (
                reconstruction_error is not None
                and reconstruction_error < 0
            ):
                raise ValueError(
                    "Reconstruction error cannot be negative."
                )

            if (
                reconstruction_error_max is not None
                and reconstruction_error_max < 0
            ):
                raise ValueError(
                    "Maximum reconstruction error cannot be negative."
                )

            if (
                reconstruction_error is not None
                and reconstruction_error_max is not None
                and reconstruction_error > reconstruction_error_max
            ):
                raise ValueError(
                    "Mean reconstruction error exceeds maximum error."
                )

            # ======================================
            # INITIALIZE INVESTIGATION
            # ======================================

            findings = []
            indicators = []
            possible_causes = []

            deviation = None
            deviation_percentage = None
            z_score = None

            # ======================================
            # 1. BASELINE COMPARISON
            # ======================================

            if baseline_mean is not None:

                deviation = abs(mean - baseline_mean)

                if abs(baseline_mean) > 1e-9:

                    deviation_percentage = (
                        deviation / abs(baseline_mean)
                    ) * 100

                findings.append({
                    "observation": "Baseline comparison",
                    "baseline_mean": baseline_mean,
                    "anomaly_mean": mean,
                    "mean_deviation": round(deviation, 4),
                    "deviation_percentage": (
                        round(deviation_percentage, 2)
                        if deviation_percentage is not None
                        else None
                    )
                })

                # ==================================
                # 2. STATISTICAL DEVIATION
                # ==================================

                if baseline_std is not None:

                    if baseline_std > self.baseline_std_epsilon:

                        z_score = deviation / baseline_std

                        findings.append({
                            "observation": "Statistical deviation",
                            "z_score": round(z_score, 4),
                            "threshold": self.z_score_threshold
                        })

                        if z_score >= self.z_score_threshold:

                            indicators.append(
                                "Significant statistical deviation"
                            )

                            possible_causes.extend([
                                "Unusual system behaviour",
                                "Sensor or hardware malfunction",
                                "Possible telemetry integrity issue"
                            ])

                    else:

                        findings.append({
                            "observation": "Baseline variability",
                            "details": (
                                "Baseline variability is extremely low. "
                                "A conventional Z-score is unreliable."
                            )
                        })

                        if deviation > self.baseline_std_epsilon:

                            indicators.append(
                                "Deviation from nearly constant baseline"
                            )

                            possible_causes.append(
                                "Unexpected change from stable telemetry"
                            )

            else:

                findings.append({
                    "observation": "Baseline comparison unavailable",
                    "details": (
                        "Insufficient surrounding observations "
                        "to establish a baseline."
                    )
                })

            # ======================================
            # 3. TELEMETRY VARIABILITY
            # ======================================

            if minimum == maximum:

                findings.append({
                    "observation": "Constant telemetry values",
                    "details": (
                        "All telemetry values in this interval are identical."
                    )
                })

                indicators.append("Constant anomaly interval")

                possible_causes.append(
                    "Possible sensor stuck-value or frozen telemetry"
                )

            # ======================================
            # 4. ANOMALY PERSISTENCE
            # ======================================

            persistent = duration >= self.persistence_threshold

            if persistent:

                indicators.append("Persistent anomalous interval")

                possible_causes.extend([
                    "Persistent hardware or sensor issue",
                    "Sustained telemetry disturbance"
                ])

                findings.append({
                    "observation": "Anomaly persistence",
                    "duration": duration,
                    "threshold": self.persistence_threshold,
                    "details": (
                        "The anomaly extends across the configured "
                        "persistence threshold."
                    )
                })

            # ======================================
            # 5. LSTM RECONSTRUCTION EVIDENCE
            # ======================================

            if reconstruction_error is not None:

                findings.append({
                    "observation": "LSTM reconstruction error",
                    "mean_error": reconstruction_error,
                    "maximum_error": reconstruction_error_max,
                    "details": (
                        "Reconstruction error was supplied by the "
                        "anomaly detection model. Its magnitude requires "
                        "model-specific calibration."
                    )
                })

                indicators.append(
                    "LSTM reconstruction error available"
                )

            # ======================================
            # 6. ANOMALY CLASSIFICATION
            # ======================================

            if anomaly_class == "contextual":

                findings.append({
                    "observation": "Contextual anomaly",
                    "details": (
                        "Telemetry behaviour was identified as unusual "
                        "in its surrounding context."
                    )
                })

            elif anomaly_class == "point":

                findings.append({
                    "observation": "Point anomaly",
                    "details": (
                        "An unusual observation or interval "
                        "was identified."
                    )
                })

            else:

                findings.append({
                    "observation": "Anomaly classification",
                    "details": (
                        f"Classification supplied: {anomaly_class}"
                    )
                })

            # ======================================
            # 7. DETERMINE INVESTIGATION OUTCOME
            # ======================================

            significant_deviation = (
                z_score is not None
                and z_score >= self.z_score_threshold
            )

            near_constant_deviation = (
                baseline_std is not None
                and baseline_std <= self.baseline_std_epsilon
                and deviation is not None
                and deviation > self.baseline_std_epsilon
            )

            if significant_deviation or near_constant_deviation:

                outcome = "requires_security_investigation"

            elif minimum == maximum:

                outcome = "sensor_fault_candidate"

            elif persistent:

                outcome = "persistent_anomaly_requires_investigation"

            else:

                outcome = "inconclusive"

            if not possible_causes:

                possible_causes.append(
                    "Insufficient evidence to identify the cause."
                )

            # ======================================
            # 8. CREATE INVESTIGATION REPORT
            # ======================================

            investigation_results.append({

                "channel_id": evidence_report["channel_id"],

                "spacecraft": evidence_report["spacecraft"],

                "sequence_number": sequence_number,

                "anomaly_interval": {
                    "start": start,
                    "end": end
                },

                "investigation_outcome": outcome,

                "findings": findings,

                "indicators": list(dict.fromkeys(indicators)),

                "possible_causes": list(
                    dict.fromkeys(possible_causes)
                ),

                "z_score": (
                    round(z_score, 4)
                    if z_score is not None
                    else None
                ),

                "confirmed_cyberattack": False,

                "corroboration_required": True,

                "additional_evidence_required": [
                    "Related telemetry channel behaviour",
                    "Historical telemetry patterns",
                    "Communication and command logs",
                    "Operational context"
                ]

            })

        # ==========================================
        # 9. RETURN INVESTIGATION REPORT
        # ==========================================

        return {

            "agent": self.agent_name,

            "channel_id": evidence_report["channel_id"],

            "spacecraft": evidence_report["spacecraft"],

            "investigated_anomalies": len(investigation_results),

            "investigation_results": investigation_results,

            "status": "investigation_completed"

        }