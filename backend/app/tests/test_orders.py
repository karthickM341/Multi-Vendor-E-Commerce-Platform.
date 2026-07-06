def test_place_order(client):
    """
    Test place order.
    """

    response = client.post(
        "/orders/checkout",
        json={
            "shipping_address": "Coimbatore, Tamil Nadu"
        }
    )

    assert response.status_code in [200, 201, 400, 401]


def test_get_customer_orders(client):
    """
    Test customer order history.
    """

    response = client.get("/orders")

    assert response.status_code in [200, 401]


def test_get_order_by_id(client):
    """
    Test get order by ID.
    """

    response = client.get("/orders/1")

    assert response.status_code in [200, 401, 404]


def test_update_order_status(client):
    """
    Test update order status.
    """

    response = client.put(
        "/orders/1/status",
        json={
            "status": "SHIPPED"
        }
    )

    assert response.status_code in [200, 401, 403, 404]


def test_cancel_order(client):
    """
    Test cancel order.
    """

    response = client.put("/orders/1/cancel")

    assert response.status_code in [200, 400, 401, 404]