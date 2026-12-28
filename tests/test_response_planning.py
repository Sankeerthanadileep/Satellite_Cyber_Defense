from agents.response_planning import ResponsePlanningAgent


def create_risk_report():

    return {
        "agent": "Risk Assessment Agent",
        "channel_id": "P-1",
        "spacecraft": "SMAP",
        "assessed_anomalies": 1,
        "risk_assessments": [
            {
                "channel_id": "P-1",
                "spacecraft": "SMAP",
                "sequence_number": 1,
                "risk_score": 70,
                "risk_level": "HIGH",
                "priority": "URGENT",
                "assessment_reasons": [
                    "Large telemetry deviation"
                ],
                "possible_causes": [
                    "Hardware malfunction"
                ],
                "requires_safety_validation": True
            }
        ],
        "status": "risk_assessment_completed"
    }


def test_response_planning():

    agent = ResponsePlanningAgent()

    report = create_risk_report()

    result = agent.plan(report)

    assert result["status"] == "response_planning_completed"

    assert result["planned_anomalies"] == 1

    plan = result["response_plans"][0]

    assert plan["risk_level"] == "HIGH"

    assert len(plan["recommended_actions"]) == 3

    assert plan["human_approval_required"] is True

    assert plan["requires_safety_validation"] is True

    assert plan["execution_status"] == "pending_safety_validation"

    print("\nResponse Planning Agent working successfully!")


def test_invalid_report():

    agent = ResponsePlanningAgent()

    try:
        agent.plan({})
    except ValueError:
        return

    assert False, "Invalid report should raise ValueError"