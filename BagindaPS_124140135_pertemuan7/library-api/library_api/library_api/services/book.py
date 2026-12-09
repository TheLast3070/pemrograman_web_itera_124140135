from ..models.book import Book


class BookService:
    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Book).order_by(Book.id).all()

    @staticmethod
    def get_by_id(dbsession, book_id):
        return dbsession.get(Book, book_id)

    @staticmethod
    def get_by_isbn(dbsession, isbn):
        return dbsession.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def create(dbsession, data):
        book = Book(**data)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def update(dbsession, book, data):
        for field, value in data.items():
            setattr(book, field, value)
        dbsession.flush()
        return book

    @staticmethod
    def delete(dbsession, book):
        dbsession.delete(book)
        dbsession.flush()