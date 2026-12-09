import transaction
from store_api.models.category import Category
from store_api.models.product import Product


def _clear_tables(dbsession):
    dbsession.query(Product).delete()
    dbsession.query(Category).delete()
    transaction.commit()


def test_create_and_get_categories_endpoint(testapp):
    # Endpoint 1: POST /api/v1/categories
    res_post = testapp.post_json('/api/v1/categories', {
        'name': 'Electronics',
        'description': 'Gadgets and electronic devices'
    }, status=201)
    assert res_post.json['name'] == 'Electronics'
    assert res_post.json['id'] is not None

    # Endpoint 2: GET /api/v1/categories
    res_get = testapp.get('/api/v1/categories', status=200)
    assert any(c['name'] == 'Electronics' for c in res_get.json)


def test_create_and_get_products_endpoint(testapp):
    cat = testapp.post_json('/api/v1/categories', {
        'name': 'Books',
        'description': 'Programming and tech books'
    }, status=201).json

    # Endpoint 3: POST /api/v1/products
    res_post = testapp.post_json('/api/v1/products', {
        'name': 'Clean Code',
        'description': 'A Handbook of Agile Software Craftsmanship',
        'price': 45.50,
        'sku': 'BOOK-001',
        'category_id': cat['id']
    }, status=201)
    assert res_post.json['name'] == 'Clean Code'
    assert res_post.json['category']['name'] == 'Books'

    # Endpoint 4: GET /api/v1/products
    res_get = testapp.get('/api/v1/products', status=200)
    assert any(p['sku'] == 'BOOK-001' for p in res_get.json)


def test_update_and_delete_product_endpoint(testapp):
    cat = testapp.post_json('/api/v1/categories', {'name': 'Accessories'}, status=201).json
    prod = testapp.post_json('/api/v1/products', {
        'name': 'Wireless Mouse',
        'price': 25.00,
        'sku': 'ACC-101',
        'category_id': cat['id']
    }, status=201).json

    # Endpoint 5: PUT /api/v1/products/{id}
    res_put = testapp.put_json(f"/api/v1/products/{prod['id']}", {
        'name': 'Gaming Wireless Mouse',
        'price': 35.00
    }, status=200)
    assert res_put.json['name'] == 'Gaming Wireless Mouse'
    assert res_put.json['price'] == 35.00

    # Endpoint 6: DELETE /api/v1/products/{id}
    testapp.delete(f"/api/v1/products/{prod['id']}", status=204)
    testapp.get(f"/api/v1/products/{prod['id']}", status=404)