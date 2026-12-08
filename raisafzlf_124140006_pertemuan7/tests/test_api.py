from library_api.models.author import Author
from library_api.models.book import Book


def test_author_model(dbsession):
    author = Author(name='Tere Liye', bio='Penulis')
    dbsession.add(author)
    dbsession.flush()
    assert author.id is not None
    assert author.created_at is not None


def test_book_relationship(dbsession):
    author = Author(name='Andrea Hirata')
    dbsession.add(author)
    dbsession.flush()

    book = Book(title='Laskar Pelangi', isbn='9789793062792',
                price=95000, author_id=author.id)
    dbsession.add(book)
    dbsession.flush()

    assert book.author.name == 'Andrea Hirata'
    assert author.books[0].title == 'Laskar Pelangi'
    assert book.is_active is True


def test_create_and_get_author(testapp):
    res = testapp.post_json('/api/v1/authors', {'name': 'Pramoedya'}, status=201)
    assert res.json['name'] == 'Pramoedya'

    res = testapp.get('/api/v1/authors', status=200)
    assert any(a['name'] == 'Pramoedya' for a in res.json)


def test_create_book_validation(testapp):
    author = testapp.post_json('/api/v1/authors', {'name': 'Penulis A'}, status=201).json

    res = testapp.post_json('/api/v1/books', {
        'title': 'Buku Satu', 'isbn': '9786020000111',
        'price': 50000, 'author_id': author['id'],
    }, status=201)
    assert res.json['author']['name'] == 'Penulis A'

    testapp.post_json('/api/v1/books', {
        'title': 'Buku Dua', 'isbn': '9786020000111',
        'price': 50000, 'author_id': author['id'],
    }, status=400)

    testapp.post_json('/api/v1/books', {
        'title': 'Buku Tiga', 'isbn': '9786020000222',
        'price': 50000, 'author_id': 9999,
    }, status=400)

    testapp.post_json('/api/v1/books', {
        'title': 'Buku Empat', 'isbn': '9786020000333',
        'price': -1, 'author_id': author['id'],
    }, status=400)
