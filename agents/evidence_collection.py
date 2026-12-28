import numpy as np
from numbers import Integral


class EvidenceCollectionAgent:

    def __init__(self, context_window=10):

        if isinstance(context_window, bool) or not isinstance(
            context_window, Integral
        ):
            raise ValueError("Context window must be a non-negative integer.")

        if context_window < 0:
            raise ValueError("Context window cannot be negative.")

        self.context_window = int(context_window)

    def collect(
        self,
        channel_id,
        spacecraft,
        telemetry,
        anomaly_sequences,
        anomaly_classes=None,
        reconstruction_errors=None
    ):

        # ==========================================
        # 1. VALIDATE TELEMETRY
        # ==========================================

        try:
            values = np.asarray(telemetry, dtype=float)
        except (TypeError, ValueError):
            raise ValueError("Telemetry must contain numeric values.")

        if values.ndim != 1:
            raise ValueError("Telemetry must be a one-dimensional array.")

        if len(values) == 0:
            raise ValueError("Telemetry data is empty.")

        if not np.isfinite(values).all():
            raise ValueError("Telemetry contains invalid values.")

        # ==========================================
        # 2. VALIDATE ANOMALY INTERVALS
        # ==========================================

        if anomaly_sequences is None:
            raise ValueError("Anomaly sequences cannot be None.")

        try:
            intervals = list(anomaly_sequences)
        except TypeError:
            raise ValueError("Anomaly sequences must be iterable.")

        # ==========================================
        # 3. VALIDATE ANOMALY CLASSES
        # ==========================================

        if anomaly_classes is not None:

            try:
                classes = list(anomaly_classes)
            except TypeError:
                raise ValueError("Anomaly classes must be iterable.")

            if len(classes) != len(intervals):
                raise ValueError(
                    "Anomaly classes must match the number of intervals."
                )

            for anomaly_class in classes:
                if not isinstance(anomaly_class, str) or not anomaly_class.strip():
                    raise ValueError(
                        "Each anomaly class must be a non-empty string."
                    )

        else:
            classes = ["unknown"] * len(intervals)

        # ==========================================
        # 4. VALIDATE RECONSTRUCTION ERRORS
        # ==========================================

        errors = None

        if reconstruction_errors is not None:

            try:
                errors = np.asarray(
                    reconstruction_errors,
                    dtype=float
                )
            except (TypeError, ValueError):
                raise ValueError(
                    "Reconstruction errors must contain numeric values."
                )

            if errors.ndim != 1 or len(errors) != len(values):
                raise ValueError(
                    "Reconstruction errors must match telemetry length."
                )

            if not np.isfinite(errors).all():
                raise ValueError(
                    "Reconstruction errors contain invalid values."
                )

        # ==========================================
        # 5. COLLECT EVIDENCE
        # ==========================================

        evidence_segments = []

        for index, interval in enumerate(intervals):

            if not isinstance(interval, (list, tuple, np.ndarray)):
                raise ValueError(
                    f"Invalid anomaly interval: {interval}"
                )

            if len(interval) != 2:
                raise ValueError(
                    "Each interval must contain start and end."
                )

            start, end = interval

            # Reject floating-point and boolean indices.
            if (
                isinstance(start, bool)
                or isinstance(end, bool)
                or not isinstance(start, Integral)
                or not isinstance(end, Integral)
            ):
                raise ValueError(
                    f"Anomaly interval indices must be integers: {interval}"
                )

            start = int(start)
            end = int(end)

            if start < 0 or end < start or end >= len(values):
                raise ValueError(
                    f"Invalid anomaly interval: {interval}"
                )

            # ======================================
            # EXTRACT ANOMALY SEGMENT
            # ======================================

            segment = values[start:end + 1]

            # ======================================
            # EXTRACT SURROUNDING CONTEXT
            # ======================================

            context_start = max(
                0, start - self.context_window
            )

            context_end = min(
                len(values), end + self.context_window + 1
            )

            context = values[context_start:context_end]

            # Baseline excludes the anomaly itself.
            baseline = np.concatenate([
                values[context_start:start],
                values[end + 1:context_end]
            ])

            # ======================================
            # CALCULATE BASELINE STATISTICS
            # ======================================

            baseline_mean = (
                float(np.mean(baseline))
                if len(baseline) > 0 else None
            )

            baseline_std = (
                float(np.std(baseline))
                if len(baseline) > 0 else None
            )

            # ======================================
            # CREATE EVIDENCE RECORD
            # ======================================

            evidence = {
                "sequence_number": index + 1,

                "start_index": start,
                "end_index": end,

                "anomaly_class": classes[index],

                "duration": len(segment),

                "minimum": float(np.min(segment)),
                "maximum": float(np.max(segment)),
                "mean": float(np.mean(segment)),
                "standard_deviation": float(np.std(segment)),
                "median": float(np.median(segment)),

                "context_mean": float(np.mean(context)),

                "baseline_mean": baseline_mean,
                "baseline_std": baseline_std,
                "baseline_observations": int(len(baseline)),

                "baseline_available": len(baseline) > 0
            }

            # ======================================
            # INCLUDE LSTM RECONSTRUCTION EVIDENCE
            # ======================================

            if errors is not None:

                error_segment = errors[start:end + 1]

                evidence["reconstruction_error_mean"] = float(
                    np.mean(error_segment)
                )

                evidence["reconstruction_error_max"] = float(
                    np.max(error_segment)
                )

            evidence_segments.append(evidence)

        # ==========================================
        # 6. RETURN EVIDENCE REPORT
        # ==========================================

        return {
            "agent": "Evidence Collection Agent",

            "channel_id": channel_id,
            "spacecraft": spacecraft,

            "total_observations": len(values),

            "number_of_anomalies": len(evidence_segments),

            "evidence": evidence_segments,

            "status": "evidence_collected"
        }