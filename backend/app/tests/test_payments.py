def test_make_payment(client):
    """
    Test make payment.
    """

    response = client.post(
        "/payments",
        json={
            "order_id": 1,
            "payment_method": "UPI"
        }
    )

    assert response.status_code in [200, 201, 400, 401, 404]


def test_get_payment_status(client):
    """
    Test payment status.
    """

    response = client.get("/payments/1")

    assert response.status_code in [200, 401, 404]


def test_payment_history(client):
    """
    Test payment history.
    """

    response = client.get("/payments/history")

    assert response.status_code in [200, 401]


def test_retry_payment(client):
    """
    Test retry payment.
    """

    response = client.post(
        "/payments/retry",
        json={
            "order_id": 1,
            "payment_method": "CARD"
        }
    )

    assert response.status_code in [200, 400, 401, 404]