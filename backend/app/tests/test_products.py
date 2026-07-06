def test_get_all_products(client):
    """
    Test get all products.
    """

    response = client.get("/products")

    assert response.status_code == 200


def test_get_product_by_id(client):
    """
    Test get product by ID.
    """

    response = client.get("/products/1")

    assert response.status_code in [200, 404]


def test_create_product(client):
    """
    Test create product.
    """

    response = client.post(
        "/products",
        json={
            "category_id": 1,
            "name": "Laptop",
            "description": "Gaming Laptop",
            "price": 75000,
            "stock": 10,
            "image_url": "https://example.com/laptop.jpg",
            "sku": "LAP-001"
        }
    )

    assert response.status_code in [200, 201, 401, 403]


def test_update_product(client):
    """
    Test update product.
    """

    response = client.put(
        "/products/1",
        json={
            "name": "Updated Laptop",
            "price": 80000,
            "stock": 15
        }
    )

    assert response.status_code in [200, 401, 403, 404]


def test_delete_product(client):
    """
    Test delete product.
    """

    response = client.delete("/products/1")

    assert response.status_code in [200, 401, 403, 404]


def test_search_products(client):
    """
    Test search products.
    """

    response = client.get("/products/search?keyword=laptop")

    assert response.status_code == 200


def test_products_by_category(client):
    """
    Test products by category.
    """

    response = client.get("/products/category/1")

    assert response.status_code in [200, 404]


def test_update_stock(client):
    """
    Test update product stock.
    """

    response = client.put(
        "/products/1/stock",
        json={
            "stock": 25
        }
    )

    assert response.status_code in [200, 401, 403, 404]