from ..models.author import Author
from ..models.book import Book


class AuthorService:
    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Author).all()

    @staticmethod
    def get_by_id(dbsession, author_id):
        return dbsession.get(Author, author_id)

    @staticmethod
    def create(dbsession, data):
        author = Author(**data)
        dbsession.add(author)
        dbsession.flush()
        return author

    @staticmethod
    def update(dbsession, author, data):
        for field, value in data.items():
            setattr(author, field, value)
        dbsession.flush()
        return author

    @staticmethod
    def has_active_books(dbsession, author):
        return dbsession.query(Book).filter(
            Book.author_id == author.id, Book.is_active == True
        ).count() > 0

    @staticmethod
    def delete(dbsession, author):
        dbsession.delete(author)
        dbsession.flush()