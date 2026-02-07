from app.main import app
from fastapi.testclient import TestClient


def test_run_universal_agent_endpoint_returns_response() -> None:
    client = TestClient(app)

    response = client.post(
        "/api/v1/agent/run",
        json={"message": "Think about architecture tradeoffs for my universal agent"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["route"] == "tool_then_subagent"
    assert payload["used_tool"] == "think"
    assert payload["used_subagent"] == "analyst"
    assert payload["response"]
    assert payload["trace"]


def test_run_universal_agent_endpoint_requests_clarification_for_ambiguous_input() -> None:
    client = TestClient(app)

    response = client.post("/api/v1/agent/run", json={"message": "hi"})

    assert response.status_code == 200
    payload = response.json()
    assert payload["route"] == "ask_user"
    assert payload["needs_user_input"] is True
