from marshmallow import Schema, fields, validate
from .category import CategorySchema


class ProductSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    sku = fields.String(required=True, validate=validate.Length(min=5, max=50))
    category_id = fields.Integer(required=True)
    category = fields.Nested(CategorySchema(only=('id', 'name')), dump_only=True)
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class ProductUpdateSchema(Schema):
    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0.01))
    category_id = fields.Integer()
    is_active = fields.Boolean()