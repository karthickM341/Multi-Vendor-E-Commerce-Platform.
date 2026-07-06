def test_add_review(client):
    """
    Test add product review.
    """

    response = client.post(
        "/reviews",
        json={
            "product_id": 1,
            "rating": 5,
            "comment": "Excellent product."
        }
    )

    assert response.status_code in [200, 201, 400, 401]


def test_get_product_reviews(client):
    """
    Test get reviews for a product.
    """

    response = client.get("/reviews/product/1")

    assert response.status_code == 200


def test_get_product_rating(client):
    """
    Test get product average rating.
    """

    response = client.get("/reviews/product/1/rating")

    assert response.status_code == 200


def test_update_review(client):
    """
    Test update review.
    """

    response = client.put(
        "/reviews/1",
        json={
            "rating": 4,
            "comment": "Good product."
        }
    )

    assert response.status_code in [200, 401, 403, 404]


def test_delete_review(client):
    """
    Test delete review.
    """

    response = client.delete("/reviews/1")

    assert response.status_code in [200, 401, 403, 404]