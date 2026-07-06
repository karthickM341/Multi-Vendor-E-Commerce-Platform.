def test_register(client):
    """
    Test user registration.
    """

    response = client.post(
        "/auth/register",
        json={
            "full_name": "Test User",
            "email": "testuser@example.com",
            "phone": "9876543210",
            "password": "Password@123",
            "role": "CUSTOMER"
        }
    )

    assert response.status_code in [200, 201]


def test_login(client):
    """
    Test user login.
    """

    response = client.post(
        "/auth/login",
        json={
            "email": "testuser@example.com",
            "password": "Password@123"
        }
    )

    assert response.status_code == 200


def test_invalid_login(client):
    """
    Test login with invalid credentials.
    """

    response = client.post(
        "/auth/login",
        json={
            "email": "wrong@example.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code in [400, 401]


def test_duplicate_registration(client):
    """
    Test duplicate email registration.
    """

    response = client.post(
        "/auth/register",
        json={
            "full_name": "Test User",
            "email": "testuser@example.com",
            "phone": "9876543210",
            "password": "Password@123",
            "role": "CUSTOMER"
        }
    )

    assert response.status_code in [400, 409]


def test_get_profile_without_token(client):
    """
    Test accessing profile without JWT token.
    """

    response = client.get("/auth/profile")

    assert response.status_code == 401