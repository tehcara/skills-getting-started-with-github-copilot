def test_delete_participant_success_removes_email(client):
    email = "michael@mergington.edu"

    response = client.delete(
        "/activities/Chess Club/participants",
        params={"email": email},
    )

    assert response.status_code == 200
    assert response.json()["message"] == f"Removed {email} from Chess Club"

    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]
    assert email not in participants


def test_delete_invalid_activity_returns_404(client):
    response = client.delete(
        "/activities/Not A Real Club/participants",
        params={"email": "michael@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_delete_missing_participant_returns_404(client):
    response = client.delete(
        "/activities/Chess Club/participants",
        params={"email": "notfound@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found"


def test_delete_case_insensitive_email_match(client):
    response = client.delete(
        "/activities/Chess Club/participants",
        params={"email": "MICHAEL@MERGINGTON.EDU"},
    )

    assert response.status_code == 200

    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]
    assert "michael@mergington.edu" not in participants


def test_delete_ignores_surrounding_email_whitespace(client):
    response = client.delete(
        "/activities/Chess Club/participants",
        params={"email": "  daniel@mergington.edu   "},
    )

    assert response.status_code == 200

    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]
    assert "daniel@mergington.edu" not in participants
