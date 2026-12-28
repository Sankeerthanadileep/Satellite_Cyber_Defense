from agents.risk_assessment import RiskAssessmentAgent


def create_investigation_report():

    return {
        "agent": "Threat Investigation Agent",
        "channel_id": "P-1",
        "spacecraft": "SMAP",
        "investigated_anomalies": 1,

        "investigation_results": [
            {
                "channel_id": "P-1",
                "spacecraft": "SMAP",
                "sequence_number": 1,

                "investigation_outcome":
                    "requires_security_investigation",

                "indicators": [
                    "Significant statistical deviation",
                    "LSTM reconstruction error available"
                ],

                "possible_causes": [
                    "Unusual system behaviour",
                    "Sensor or hardware malfunction"
                ],

                "z_score": 17.0763,

                "confirmed_cyberattack": False
            }
        ],

        "status": "investigation_completed"
    }


def test_risk_assessment():

    agent = RiskAssessmentAgent()

    report = create_investigation_report()

    result = agent.assess(report)

    assert result["status"] == "risk_assessment_completed"
    assert result["assessed_anomalies"] == 1

    assessment = result["risk_assessments"][0]

    assert assessment["risk_score"] == 50
    assert assessment["risk_level"] == "MEDIUM"
    assert assessment["priority"] == "PRIORITIZED"

    assert assessment["z_score"] == 17.0763

    assert assessment["requires_safety_validation"] is True

    assert assessment["confirmed_cyberattack"] is False

    print("\nRisk Assessment Agent working successfully!")
    print(result)


def test_invalid_report():

    agent = RiskAssessmentAgent()

    try:
        agent.assess({})
    except ValueError:
        return

    assert False, "Invalid report should raise ValueError"