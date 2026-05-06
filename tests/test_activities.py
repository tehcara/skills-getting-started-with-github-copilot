def test_get_activities_returns_dict_and_expected_keys(client):
    response = client.get("/activities")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data


def test_get_activities_contains_participants_arrays(client):
    response = client.get("/activities")

    assert response.status_code == 200
    data = response.json()

    for activity in data.values():
        assert "participants" in activity
        assert isinstance(activity["participants"], list)
