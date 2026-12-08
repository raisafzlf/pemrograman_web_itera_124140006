import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.author import Author
from ..models.book import Book


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)

        author = dbsession.query(Author).filter_by(name='Andrea Hirata').first()
        if not author:
            author = Author(name='Andrea Hirata', bio='Penulis novel Laskar Pelangi')
            dbsession.add(author)
            dbsession.flush()

        seed_books = [
            Book(title='Laskar Pelangi', isbn='9789793062792', price=95000, author_id=author.id),
            Book(title='Sang Pemimpi', isbn='9789793062808', price=89000, author_id=author.id),
        ]
        for book in seed_books:
            if not dbsession.query(Book).filter_by(isbn=book.isbn).first():
                dbsession.add(book)


if __name__ == '__main__':
    main()