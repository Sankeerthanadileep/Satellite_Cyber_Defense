import json

from utils.dataset_loader import SatelliteDatasetLoader

from agents.evidence_collection import EvidenceCollectionAgent
from agents.threat_investigation import ThreatInvestigationAgent
from agents.risk_assessment import RiskAssessmentAgent
from agents.response_planning import ResponsePlanningAgent


def run_pipeline(
    channel_id,
    spacecraft,
    telemetry,
    anomaly_sequences,
    anomaly_classes=None,
    reconstruction_errors=None
):

    evidence_agent = EvidenceCollectionAgent()

    evidence_report = evidence_agent.collect(
        channel_id=channel_id,
        spacecraft=spacecraft,
        telemetry=telemetry,
        anomaly_sequences=anomaly_sequences,
        anomaly_classes=anomaly_classes,
        reconstruction_errors=reconstruction_errors
    )

    investigation_agent = ThreatInvestigationAgent()

    investigation_report = investigation_agent.investigate(
        evidence_report
    )

    risk_agent = RiskAssessmentAgent()

    risk_report = risk_agent.assess(
        investigation_report
    )

    response_agent = ResponsePlanningAgent()

    response_report = response_agent.plan(
        risk_report
    )

    return {
        "evidence_report": evidence_report,
        "investigation_report": investigation_report,
        "risk_report": risk_report,
        "response_report": response_report
    }


def main():

    print("\n========== SATELLITE CYBER DEFENSE ==========")

    # Load actual NASA SMAP P-1 dataset
    loader = SatelliteDatasetLoader()

    data = loader.load_channel("P-1")

    print("\nDataset loaded successfully.")
    print("Spacecraft:", data["spacecraft"])
    print("Channel:", data["channel_id"])
    print("Test observations:", len(data["test_values"]))

    # Benchmark annotations are used for integration testing.
    # These are NOT LSTM predictions.
    result = run_pipeline(
        channel_id=data["channel_id"],
        spacecraft=data["spacecraft"],
        telemetry=data["test_values"],
        anomaly_sequences=data["anomaly_intervals"],
        anomaly_classes=data["anomaly_classes"]
    )

    print("\n========== EVIDENCE COLLECTION ==========")
    print(json.dumps(result["evidence_report"], indent=4))

    print("\n========== THREAT INVESTIGATION ==========")
    print(json.dumps(result["investigation_report"], indent=4))

    print("\n========== RISK ASSESSMENT ==========")
    print(json.dumps(result["risk_report"], indent=4))

    print("\n========== RESPONSE PLANNING ==========")
    print(json.dumps(result["response_report"], indent=4))

    print("\n========== PIPELINE COMPLETED ==========")
    print("Input: NASA SMAP P-1 benchmark annotations")
    print("LSTM predictions: Not integrated yet")
    print("Response execution: Not performed")


if __name__ == "__main__":
    main()