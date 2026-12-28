class ThreatInvestigationAgent:

    def __init__(self, z_score_threshold=3.0):
        self.agent_name = "Threat Investigation Agent"
        self.z_score_threshold = z_score_threshold

    def investigate(self, evidence_report):

        if not isinstance(evidence_report, dict):
            raise ValueError("Invalid evidence report.")

        if evidence_report.get("status") != "evidence_collected":
            raise ValueError("Evidence collection is incomplete.")

        evidence_list = evidence_report.get("evidence", [])

        if not evidence_list:
            raise ValueError("No evidence available for investigation.")

        investigation_results = []

        for evidence in evidence_list:

            duration = evidence["duration"]
            anomaly_class = evidence["anomaly_class"]

            minimum = evidence["minimum"]
            maximum = evidence["maximum"]
            mean = evidence["mean"]

            baseline_mean = evidence.get("baseline_mean")
            baseline_std = evidence.get("baseline_std")

            reconstruction_error = evidence.get(
                "reconstruction_error_mean"
            )

            findings = []
            indicators = []
            possible_causes = []

            # 1. Compare anomaly with its baseline

            deviation = None
            deviation_percentage = None
            z_score = None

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

                # 2. Calculate Z-score

                if baseline_std is not None:

                    if baseline_std > 1e-9:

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
                                "Baseline has almost no variation. "
                                "Z-score cannot be reliably calculated."
                            )
                        })

                        if deviation > 1e-9:

                            indicators.append(
                                "Deviation from nearly constant baseline"
                            )

                            possible_causes.append(
                                "Unexpected change from stable telemetry"
                            )

            # 3. Examine telemetry variability

            if minimum == maximum:

                findings.append({
                    "observation": "Constant telemetry values",
                    "details": (
                        "No variation observed within the anomaly interval."
                    )
                })

                possible_causes.append(
                    "Possible sensor stuck-value or frozen telemetry"
                )

                indicators.append("Constant anomaly interval")

            # 4. Examine anomaly duration

            if duration >= 100:

                indicators.append("Persistent anomalous interval")

                possible_causes.extend([
                    "Persistent hardware or sensor issue",
                    "Sustained telemetry disturbance"
                ])

            # 5. Examine reconstruction errors

            if reconstruction_error is not None:

                findings.append({
                    "observation": "LSTM reconstruction error",
                    "mean_error": reconstruction_error,
                    "maximum_error": evidence.get(
                        "reconstruction_error_max"
                    ),
                    "details": (
                        "Reconstruction error was supplied by "
                        "the anomaly detection model. Its magnitude "
                        "requires model-specific calibration."
                    )
                })

                indicators.append(
                    "LSTM reconstruction error available"
                )

            # 6. Examine anomaly classification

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

            # 7. Determine investigation outcome

            if (
                z_score is not None
                and z_score >= self.z_score_threshold
            ):

                outcome = "requires_security_investigation"

            elif (
                baseline_std is not None
                and baseline_std <= 1e-9
                and deviation is not None
                and deviation > 1e-9
            ):

                outcome = "requires_security_investigation"

            elif minimum == maximum:

                outcome = "sensor_fault_candidate"

            elif duration >= 100:

                outcome = "persistent_anomaly_requires_investigation"

            else:

                outcome = "inconclusive"

            if not possible_causes:

                possible_causes.append(
                    "Insufficient evidence to identify the cause."
                )

            investigation_results.append({

                "channel_id": evidence_report["channel_id"],

                "spacecraft": evidence_report["spacecraft"],

                "sequence_number": evidence["sequence_number"],

                "anomaly_interval": {
                    "start": evidence["start_index"],
                    "end": evidence["end_index"]
                },

                "investigation_outcome": outcome,

                "findings": findings,

                "indicators": indicators,

                "possible_causes": list(dict.fromkeys(possible_causes)),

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

        return {

            "agent": self.agent_name,

            "channel_id": evidence_report["channel_id"],

            "spacecraft": evidence_report["spacecraft"],

            "investigated_anomalies": len(investigation_results),

            "investigation_results": investigation_results,

            "status": "investigation_completed"

        }
