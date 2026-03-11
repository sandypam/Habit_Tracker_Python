def test_stats_page_loads(logged_in_client):
    response = logged_in_client.get("/stats")
    assert response.status_code == 200
    assert b"Stats" in response.data or b"Weekly" in response.data