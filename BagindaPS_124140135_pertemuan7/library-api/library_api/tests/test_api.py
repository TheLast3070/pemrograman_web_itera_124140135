def _make_author(testapp, email='budi@example.com'):
    return testapp.post_json(
        '/api/v1/authors',
        {'name': 'Budi Santoso', 'email': email, 'bio': 'Penulis'},
        status=201,
    ).json


def test_create_and_list_authors(testapp):
    author = _make_author(testapp)
    assert author['id'] is not None
    res = testapp.get('/api/v1/authors', status=200)
    assert len(res.json) == 1


def test_create_book_with_author(testapp):
    author = _make_author(testapp, 'sari@example.com')
    res = testapp.post_json(
        '/api/v1/books',
        {
            'title': 'Belajar Pyramid',
            'isbn': 'ISBN-12345',
            'price': 75000,
            'published_year': 2024,
            'author_id': author['id'],
        },
        status=201,
    )
    assert res.json['author']['name'] == 'Budi Santoso'
    assert len(testapp.get('/api/v1/books', status=200).json) == 1


def test_create_book_invalid_author(testapp):
    testapp.post_json(
        '/api/v1/books',
        {'title': 'Buku X', 'isbn': 'ISBN-99999', 'price': 10, 'author_id': 9999},
        status=400,
    )