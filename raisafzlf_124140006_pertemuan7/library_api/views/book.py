from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.author import AuthorService
from ..services.book import BookService
from ..schemas.book import BookSchema, BookUpdateSchema


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def get_books(request):
    books = BookService.get_all(request.dbsession)
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    try:
        data = BookSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if not AuthorService.get_by_id(request.dbsession, data['author_id']):
        raise HTTPBadRequest(json={'errors': {'author_id': ['Author tidak ditemukan']}})
    if BookService.get_by_isbn(request.dbsession, data['isbn']):
        raise HTTPBadRequest(json={'errors': {'isbn': ['ISBN sudah terdaftar']}})

    book = BookService.create(request.dbsession, data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book or not book.is_active:
        raise HTTPNotFound()
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book or not book.is_active:
        raise HTTPNotFound()
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    try:
        data = BookUpdateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if 'author_id' in data and not AuthorService.get_by_id(request.dbsession, data['author_id']):
        raise HTTPBadRequest(json={'errors': {'author_id': ['Author tidak ditemukan']}})

    book = BookService.update(request.dbsession, book, data)
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book or not book.is_active:
        raise HTTPNotFound()
    BookService.delete(request.dbsession, book)
    return HTTPNoContent()