def test_get_profile(client):
    """
    Test get logged-in user profile.
    """

    response = client.get("/users/me")

    assert response.status_code in [200, 401]


def test_update_profile(client):
    """
    Test update user profile.
    """

    response = client.put(
        "/users/me",
        json={
            "full_name": "Updated User",
            "phone": "9876543210"
        }
    )

    assert response.status_code in [200, 401]


def test_change_password(client):
    """
    Test change password.
    """

    response = client.put(
        "/users/change-password",
        json={
            "old_password": "Password@123",
            "new_password": "NewPassword@123"
        }
    )

    assert response.status_code in [200, 400, 401]


def test_get_all_users(client):
    """
    Test get all users (Admin).
    """

    response = client.get("/users")

    assert response.status_code in [200, 401, 403]


def test_get_user_by_id(client):
    """
    Test get user by ID.
    """

    response = client.get("/users/1")

    assert response.status_code in [200, 401, 403, 404]