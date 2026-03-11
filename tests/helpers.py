def login(client, email="test@example.com", password="Password123"):
    return client.post("/auth/login", data={
        "email": email,
        "password": password
    }, follow_redirects=True)