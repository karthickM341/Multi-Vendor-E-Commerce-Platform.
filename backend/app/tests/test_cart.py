def test_get_cart(client):
    """
    Test view cart.
    """

    response = client.get("/cart")

    assert response.status_code in [200, 401]


def test_add_to_cart(client):
    """
    Test add product to cart.
    """

    response = client.post(
        "/cart/add",
        json={
            "product_id": 1,
            "quantity": 2
        }
    )

    assert response.status_code in [200, 201, 401, 404]


def test_update_cart_item(client):
    """
    Test update cart item quantity.
    """

    response = client.put(
        "/cart/update/1",
        json={
            "quantity": 3
        }
    )

    assert response.status_code in [200, 401, 404]


def test_remove_cart_item(client):
    """
    Test remove item from cart.
    """

    response = client.delete("/cart/remove/1")

    assert response.status_code in [200, 401, 404]


def test_clear_cart(client):
    """
    Test clear cart.
    """

    response = client.delete("/cart/clear")

    assert response.status_code in [200, 401]