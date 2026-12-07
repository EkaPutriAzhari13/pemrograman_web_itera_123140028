from marshmallow import Schema, fields, validate
from .category import CategorySchema


class BookSchema(Schema):
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=2, max=150))
    author = fields.String(required=True, validate=validate.Length(min=2, max=100))
    isbn = fields.String(required=True, validate=validate.Length(min=5, max=20))
    published_year = fields.Integer(required=True, validate=validate.Range(min=1000, max=2100))
    stock = fields.Integer(validate=validate.Range(min=0))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    category_id = fields.Integer(required=True)
    category = fields.Nested(CategorySchema(only=('id', 'name')), dump_only=True)
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookCreateSchema(BookSchema):
    pass


class BookUpdateSchema(Schema):
    title = fields.String(validate=validate.Length(min=2, max=150))
    author = fields.String(validate=validate.Length(min=2, max=100))
    published_year = fields.Integer(validate=validate.Range(min=1000, max=2100))
    stock = fields.Integer(validate=validate.Range(min=0))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    category_id = fields.Integer()
    is_active = fields.Boolean()
