import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.category import Category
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

        cat_tech = dbsession.query(Category).filter_by(name='Teknologi').first()
        if not cat_tech:
            cat_tech = Category(name='Teknologi', description='Buku pemrograman dan IT')
            dbsession.add(cat_tech)

        cat_novel = dbsession.query(Category).filter_by(name='Fiksi').first()
        if not cat_novel:
            cat_novel = Category(name='Fiksi', description='Novel dan karya sastra')
            dbsession.add(cat_novel)

        dbsession.flush()

        seed_books = [
            Book(
                title='Clean Code',
                author='Robert C. Martin',
                isbn='9780132350884',
                published_year=2008,
                stock=5,
                description='Panduan menulis kode yang bersih',
                category_id=cat_tech.id,
            ),
            Book(
                title='Laskar Pelangi',
                author='Andrea Hirata',
                isbn='9789793062792',
                published_year=2005,
                stock=10,
                description='Novel inspiratif dari Belitung',
                category_id=cat_novel.id,
            ),
        ]
        for book in seed_books:
            if not dbsession.query(Book).filter_by(isbn=book.isbn).first():
                dbsession.add(book)


if __name__ == '__main__':
    main()
