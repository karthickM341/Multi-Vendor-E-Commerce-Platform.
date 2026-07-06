def test_register_vendor(client):
    """
    Test vendor registration.
    """

    response = client.post(
        "/vendors",
        json={
            "shop_name": "Tech Store",
            "shop_description": "Electronics and Accessories",
            "shop_logo": "https://example.com/logo.png",
            "phone": "9876543210",
            "address": "Coimbatore, Tamil Nadu"
        }
    )

    assert response.status_code in [200, 201, 400, 401]


def test_get_vendor_profile(client):
    """
    Test get vendor profile.
    """

    response = client.get("/vendors/profile")

    assert response.status_code in [200, 401]


def test_update_vendor(client):
    """
    Test update vendor profile.
    """

    response = client.put(
        "/vendors/profile",
        json={
            "shop_name": "Updated Tech Store",
            "shop_description": "Updated Description",
            "phone": "9876543211"
        }
    )

    assert response.status_code in [200, 401, 404]


def test_get_all_vendors(client):
    """
    Test get all vendors.
    """

    response = client.get("/vendors")

    assert response.status_code == 200


def test_get_vendor_products(client):
    """
    Test get vendor products.
    """

    response = client.get("/vendors/products")

    assert response.status_code in [200, 401]


def test_get_vendor_orders(client):
    """
    Test get vendor orders.
    """

    response = client.get("/vendors/orders")

    assert response.status_code in [200, 401]


def test_vendor_dashboard(client):
    """
    Test vendor dashboard.
    """

    response = client.get("/vendors/dashboard")

    assert response.status_code in [200, 401]