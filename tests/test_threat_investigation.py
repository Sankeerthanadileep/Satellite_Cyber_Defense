
from agents.threat_investigation import ThreatInvestigationAgent


def create_evidence_report():

    return {
        "agent": "Evidence Collection Agent",
        "channel_id": "P-1",
        "spacecraft": "SMAP",
        "total_observations": 1000,
        "number_of_anomalies": 1,
        "evidence": [
            {
                "sequence_number": 1,
                "start_index": 200,
                "end_index": 250,
                "anomaly_class": "contextual",
                "duration": 51,
                "minimum": 150.0,
                "maximum": 150.0,
                "mean": 150.0,
                "standard_deviation": 0.0,
                "median": 150.0,
                "context_mean": 100.0,
                "baseline_mean": 100.0,
                "reconstruction_error_mean": 0.8,
                "reconstruction_error_max": 0.9
            }
        ],
        "status": "evidence_collected"
    }


def test_threat_investigation():

    agent = ThreatInvestigationAgent()

    evidence = create_evidence_report()

    result = agent.investigate(evidence)

    assert result["status"] == "investigation_completed"
    assert result["investigated_anomalies"] == 1

    investigation = result["investigation_results"][0]

    assert investigation["channel_id"] == "P-1"
    assert investigation["confirmed_cyberattack"] is False
    assert investigation["investigation_outcome"] != ""

    print("\nThreat Investigation Agent working successfully!")
    print(result)


def test_invalid_evidence():

    agent = ThreatInvestigationAgent()

    try:
        agent.investigate({})
    except ValueError:
        return

    assert False, "Invalid evidence should raise ValueError"
