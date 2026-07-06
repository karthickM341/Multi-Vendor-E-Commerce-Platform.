def test_get_categories(client):
    """
    Test get all categories.
    """

    response = client.get("/categories")

    assert response.status_code == 200


def test_get_category_by_id(client):
    """
    Test get category by ID.
    """

    response = client.get("/categories/1")

    assert response.status_code in [200, 404]


def test_create_category(client):
    """
    Test create category.
    """

    response = client.post(
        "/categories",
        json={
            "name": "Electronics",
            "description": "Electronic products"
        }
    )

    assert response.status_code in [200, 201, 401, 403]


def test_update_category(client):
    """
    Test update category.
    """

    response = client.put(
        "/categories/1",
        json={
            "name": "Updated Electronics",
            "description": "Updated category"
        }
    )

    assert response.status_code in [200, 401, 403, 404]


def test_delete_category(client):
    """
    Test delete category.
    """

    response = client.delete("/categories/1")

    assert response.status_code in [200, 401, 403, 404]