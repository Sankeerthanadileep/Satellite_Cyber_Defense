import numpy as np


class EvidenceCollectionAgent:

    def __init__(self, context_window=10):
        self.context_window = context_window

    def collect(
        self,
        channel_id,
        spacecraft,
        telemetry,
        anomaly_sequences,
        anomaly_classes=None,
        reconstruction_errors=None
    ):

        values = np.asarray(telemetry, dtype=float)

        if values.ndim != 1:
            raise ValueError("Telemetry must be a one-dimensional array.")

        if len(values) == 0:
            raise ValueError("Telemetry data is empty.")

        if not np.isfinite(values).all():
            raise ValueError("Telemetry contains invalid values.")

        if self.context_window < 0:
            raise ValueError("Context window cannot be negative.")

        errors = None

        if reconstruction_errors is not None:
            errors = np.asarray(reconstruction_errors, dtype=float)

            if errors.ndim != 1 or len(errors) != len(values):
                raise ValueError(
                    "Reconstruction errors must match telemetry length."
                )

            if not np.isfinite(errors).all():
                raise ValueError(
                    "Reconstruction errors contain invalid values."
                )

        evidence_segments = []

        for index, interval in enumerate(anomaly_sequences):

            if len(interval) != 2:
                raise ValueError("Each interval must contain start and end.")

            start, end = map(int, interval)

            if start < 0 or end < start or end >= len(values):
                raise ValueError(f"Invalid anomaly interval: {interval}")

            segment = values[start:end + 1]

            context_start = max(0, start - self.context_window)
            context_end = min(
                len(values), end + self.context_window + 1
            )

            context = values[context_start:context_end]

            baseline = np.concatenate([
                values[context_start:start],
                values[end + 1:context_end]
            ])

            anomaly_class = (
                anomaly_classes[index]
                if anomaly_classes and index < len(anomaly_classes)
                else "unknown"
            )

            baseline_mean = (
                float(np.mean(baseline))
                if len(baseline) else None
            )

            baseline_std = (
                float(np.std(baseline))
                if len(baseline) else None
            )

            evidence = {
                "sequence_number": index + 1,
                "start_index": start,
                "end_index": end,
                "anomaly_class": anomaly_class,
                "duration": len(segment),

                "minimum": float(np.min(segment)),
                "maximum": float(np.max(segment)),
                "mean": float(np.mean(segment)),
                "standard_deviation": float(np.std(segment)),
                "median": float(np.median(segment)),

                "context_mean": (
                    float(np.mean(context))
                    if len(context) else None
                ),

                "baseline_mean": baseline_mean,
                "baseline_std": baseline_std,
                "baseline_observations": len(baseline)
            }

            if errors is not None:

                error_segment = errors[start:end + 1]

                evidence["reconstruction_error_mean"] = float(
                    np.mean(error_segment)
                )

                evidence["reconstruction_error_max"] = float(
                    np.max(error_segment)
                )

            evidence_segments.append(evidence)

        return {
            "agent": "Evidence Collection Agent",
            "channel_id": channel_id,
            "spacecraft": spacecraft,
            "total_observations": len(values),
            "number_of_anomalies": len(evidence_segments),
            "evidence": evidence_segments,
            "status": "evidence_collected"
        }
