def test_dashboard_loads_for_logged_in_user(logged_in_client):
    response = logged_in_client.get("/dashboard")
    assert response.status_code == 200
    assert b"Today's Habits" in response.data or b"Progress" in response.data