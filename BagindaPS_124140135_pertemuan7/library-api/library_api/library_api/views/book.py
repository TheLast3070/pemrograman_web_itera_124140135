from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.book import BookService
from ..services.author import AuthorService
from ..schemas.book import BookSchema, BookUpdateSchema


def _json(request):
    try:
        return request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})


def _get_or_404(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book:
        raise HTTPNotFound(json={'errors': {'book': ['Book not found']}})
    return book


def _check_author(request, author_id):
    if not AuthorService.get_by_id(request.dbsession, author_id):
        raise HTTPBadRequest(json={'errors': {'author_id': ['Author does not exist']}})


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def get_books(request):
    return BookSchema(many=True).dump(BookService.get_all(request.dbsession))


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    try:
        data = BookSchema().load(_json(request))
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})
    _check_author(request, data['author_id'])
    if BookService.get_by_isbn(request.dbsession, data['isbn']):
        raise HTTPBadRequest(json={'errors': {'isbn': ['ISBN already exists']}})
    book = BookService.create(request.dbsession, data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    return BookSchema().dump(_get_or_404(request))


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    book = _get_or_404(request)
    try:
        data = BookUpdateSchema().load(_json(request))
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})
    if 'author_id' in data:
        _check_author(request, data['author_id'])
    return BookSchema().dump(BookService.update(request.dbsession, book, data))


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    BookService.delete(request.dbsession, _get_or_404(request))
    return HTTPNoContent()