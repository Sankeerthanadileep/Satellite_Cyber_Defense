import numpy as np
from agents.evidence_collection import EvidenceCollectionAgent


def test_evidence_collection():

    agent = EvidenceCollectionAgent(context_window=10)

    # Simulated telemetry readings for testing
    telemetry = np.random.default_rng(42).normal(
        100, 5, 1000
    )

    # Introduce an unusual telemetry pattern
    telemetry[200:251] = 150

    reconstruction_errors = np.zeros(1000)
    reconstruction_errors[200:251] = 0.8

    result = agent.collect(
        channel_id="P-1",
        spacecraft="SMAP",
        telemetry=telemetry,
        anomaly_sequences=[[200, 250]],
        anomaly_classes=["contextual"],
        reconstruction_errors=reconstruction_errors
    )

    assert result["status"] == "evidence_collected"
    assert result["channel_id"] == "P-1"
    assert result["spacecraft"] == "SMAP"
    assert result["number_of_anomalies"] == 1

    evidence = result["evidence"][0]

    assert evidence["start_index"] == 200
    assert evidence["end_index"] == 250
    assert evidence["duration"] == 51
    assert evidence["minimum"] == 150
    assert evidence["maximum"] == 150

    print("\nEvidence Collection Agent working successfully!")
    print(result)


def test_invalid_interval():

    agent = EvidenceCollectionAgent()

    telemetry = np.ones(100)

    try:
        agent.collect(
            "P-1",
            "SMAP",
            telemetry,
            [[200, 250]]
        )
    except ValueError:
        return

    assert False, "Invalid interval should raise ValueError"