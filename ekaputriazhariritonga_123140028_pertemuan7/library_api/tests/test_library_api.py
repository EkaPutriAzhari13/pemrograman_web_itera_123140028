from library_api.models import Category, Book


def test_category_book_relationship(dbsession):
    category = Category(name='Sains', description='Buku ilmu pengetahuan')
    dbsession.add(category)
    dbsession.flush()

    book = Book(
        title='A Brief History of Time',
        author='Stephen Hawking',
        isbn='9780553380163',
        published_year=1988,
        stock=4,
        category_id=category.id,
    )
    dbsession.add(book)
    dbsession.flush()

    assert book.id is not None
    assert book.category.name == 'Sains'
    assert len(category.books) == 1


def test_categories_endpoints(testapp):
    res_post = testapp.post_json('/api/v1/categories', {
        'name': 'Sejarah',
        'description': 'Buku sejarah dunia',
    }, status=201)
    assert res_post.json['name'] == 'Sejarah'
    cat_id = res_post.json['id']

    res_get = testapp.get('/api/v1/categories', status=200)
    assert any(c['id'] == cat_id for c in res_get.json)


def test_books_endpoints(testapp):
    cat = testapp.post_json('/api/v1/categories', {
        'name': 'Pemrograman',
        'description': 'Buku coding',
    }, status=201).json

    res_post = testapp.post_json('/api/v1/books', {
        'title': 'Fluent Python',
        'author': 'Luciano Ramalho',
        'isbn': '9781492056355',
        'published_year': 2022,
        'stock': 7,
        'category_id': cat['id'],
    }, status=201)
    assert res_post.json['title'] == 'Fluent Python'
    assert res_post.json['category']['name'] == 'Pemrograman'

    res_get = testapp.get('/api/v1/books', status=200)
    assert len(res_get.json) >= 1
