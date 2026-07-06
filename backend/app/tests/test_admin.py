def test_admin_dashboard(client):
    """
    Test admin dashboard endpoint.
    """

    response = client.get("/admin/dashboard")

    # 200 -> Authorized admin
    # 401 -> Authentication required
    # 403 -> Permission denied

    assert response.status_code in [200, 401, 403]


def test_get_users(client):
    """
    Test get all users.
    """

    response = client.get("/admin/users")

    assert response.status_code in [200, 401, 403]


def test_get_vendors(client):
    """
    Test get all vendors.
    """

    response = client.get("/admin/vendors")

    assert response.status_code in [200, 401, 403]


def test_get_products(client):
    """
    Test get all products.
    """

    response = client.get("/admin/products")

    assert response.status_code in [200, 401, 403]


def test_get_orders(client):
    """
    Test get all orders.
    """

    response = client.get("/admin/orders")

    assert response.status_code in [200, 401, 403]


def test_get_payments(client):
    """
    Test get all payments.
    """

    response = client.get("/admin/payments")

    assert response.status_code in [200, 401, 403]


def test_approve_vendor(client):
    """
    Test vendor approval.
    """

    response = client.put("/admin/vendors/1/approve")

    assert response.status_code in [200, 401, 403, 404]


def test_reject_vendor(client):
    """
    Test vendor rejection.
    """

    response = client.put("/admin/vendors/1/reject")

    assert response.status_code in [200, 401, 403, 404]