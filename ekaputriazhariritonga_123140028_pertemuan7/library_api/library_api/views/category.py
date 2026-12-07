from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent
from ..services.category import CategoryService
from ..schemas.category import (
    CategorySchema,
    CategoryCreateSchema,
    CategoryUpdateSchema,
)


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def get_categories(request):
    categories = CategoryService.get_all(request.dbsession)
    return CategorySchema(many=True).dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    try:
        data = CategoryCreateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if CategoryService.get_by_name(request.dbsession, data['name']):
        raise HTTPBadRequest(json={'errors': {'name': ['Category with this name already exists']}})

    category = CategoryService.create(request.dbsession, data)
    request.response.status = 201
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def get_category(request):
    category = CategoryService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not category or not category.is_active:
        raise HTTPNotFound()
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def update_category(request):
    category = CategoryService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not category or not category.is_active:
        raise HTTPNotFound()

    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    try:
        update_data = CategoryUpdateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    updated = CategoryService.update(request.dbsession, category, update_data)
    return CategorySchema().dump(updated)


@view_config(route_name='api_v1.category', request_method='DELETE')
def delete_category(request):
    category = CategoryService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not category or not category.is_active:
        raise HTTPNotFound()

    CategoryService.delete(request.dbsession, category)
    return HTTPNoContent()
