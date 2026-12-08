from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.author import AuthorService
from ..schemas.author import AuthorSchema, AuthorUpdateSchema


@view_config(route_name='api_v1.authors', request_method='GET', renderer='json')
def get_authors(request):
    authors = AuthorService.get_all(request.dbsession)
    return AuthorSchema(many=True).dump(authors)


@view_config(route_name='api_v1.authors', request_method='POST', renderer='json')
def create_author(request):
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    try:
        data = AuthorSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    author = AuthorService.create(request.dbsession, data)
    request.response.status = 201
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='GET', renderer='json')
def get_author(request):
    author = AuthorService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not author:
        raise HTTPNotFound()
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='PUT', renderer='json')
def update_author(request):
    author = AuthorService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not author:
        raise HTTPNotFound()
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    try:
        data = AuthorUpdateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    author = AuthorService.update(request.dbsession, author, data)
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='DELETE')
def delete_author(request):
    author = AuthorService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not author:
        raise HTTPNotFound()
    if AuthorService.has_active_books(request.dbsession, author):
        raise HTTPBadRequest(
            json={'errors': {'author': ['Author masih punya buku aktif']}}
        )
    AuthorService.delete(request.dbsession, author)
    return HTTPNoContent()