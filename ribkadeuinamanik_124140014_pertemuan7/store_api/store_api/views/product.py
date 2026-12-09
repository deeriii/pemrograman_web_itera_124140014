from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent
from ..services.product import ProductService
from ..services.category import CategoryService
from ..schemas.product import ProductSchema, ProductUpdateSchema


@view_config(route_name='api_v1.products', request_method='GET', renderer='json')
def get_products(request):
    products = ProductService.get_all(request.dbsession)
    return ProductSchema(many=True).dump(products)


@view_config(route_name='api_v1.products', request_method='POST', renderer='json')
def create_product(request):
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    try:
        data = ProductSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    category = CategoryService.get_by_id(request.dbsession, data['category_id'])
    if not category or not category.is_active:
        raise HTTPBadRequest(json={'errors': {'category_id': ['Category not found']}})

    if ProductService.get_by_sku(request.dbsession, data['sku']):
        raise HTTPBadRequest(json={'errors': {'sku': ['Product with this SKU already exists']}})

    product = ProductService.create(request.dbsession, data)
    request.response.status = 201
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='GET', renderer='json')
def get_product(request):
    product = ProductService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not product or not product.is_active:
        raise HTTPNotFound()
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='PUT', renderer='json')
def update_product(request):
    product = ProductService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not product or not product.is_active:
        raise HTTPNotFound()
    try:
        data = ProductUpdateSchema().load(request.json_body)
    except (ValueError, ValidationError) as err:
        raise HTTPBadRequest(json={'errors': getattr(err, 'messages', 'Invalid JSON')})

    if 'category_id' in data:
        category = CategoryService.get_by_id(request.dbsession, data['category_id'])
        if not category or not category.is_active:
            raise HTTPBadRequest(json={'errors': {'category_id': ['Category not found']}})

    updated = ProductService.update(request.dbsession, product, data)
    return ProductSchema().dump(updated)


@view_config(route_name='api_v1.product', request_method='DELETE')
def delete_product(request):
    product = ProductService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not product or not product.is_active:
        raise HTTPNotFound()
    ProductService.delete(request.dbsession, product)
    return HTTPNoContent()