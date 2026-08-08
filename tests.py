
from main import BooksCollector

class TestBooksCollector:
    def test_add_new_book(self):
        collector = BooksCollector()
        collector.add_new_book('Книга№1')
        assert 'Книга№1' in collector.get_books_genre()
        assert collector.get_book_genre('Книга№1') == ''

    #2 test
    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга№1')
        collector.set_book_genre('Книга№1', 'Фантастика')
        assert collector.get_book_genre('Книга№1') == 'Фантастика'

    #3 test
    def test_get_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга№1')
        collector.set_book_genre('Книга№1', 'Фантастика')
        assert collector.get_book_genre('Книга№1') == 'Фантастика'
        assert collector.get_book_genre('Книга2') == None

    #4 test
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Фантастика')

        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Ужасы')

        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга3', 'Фантастика')

        result = collector.get_books_with_specific_genre('Фантастика')
        assert result == ['Книга1', 'Книга3']

        result = collector.get_books_with_specific_genre('Детективы')
        assert result == []
        result = collector.get_books_with_specific_genre('Роман')
        assert result == []

    #5 test (Исправлено: добавлено test_ в название)
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Ужасы')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Детективы')
        result = collector.get_books_genre()
        assert result == {
            'Книга1': 'Ужасы',
            'Книга2': 'Детективы',
        }

    #6 test
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Комедии')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Ужасы')
        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга3', 'Детективы')
        result = collector.get_books_for_children()
        assert result == ['Книга1']

    #7 test
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_book_in_favorites('Книга1')
        favorites = collector.get_list_of_favorites_books()
        assert 'Книга1' in favorites

    #8 test
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_book_in_favorites('Книга1')
        collector.delete_book_from_favorites('Книга1')
        favorites = collector.get_list_of_favorites_books()
        assert 'Книга1' not in favorites

    #9 test
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Книга2')
        collector.add_book_in_favorites('Книга2')
        favorites = collector.get_list_of_favorites_books()
=======
from main import BooksCollector

class TestBooksCollector:
    def test_add_new_book(self):
        collector = BooksCollector()
        collector.add_new_book('Книга№1')
        assert 'Книга№1' in collector.get_books_genre()
        assert collector.get_book_genre('Книга№1') == ''

    #2 test
    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга№1')
        collector.set_book_genre('Книга№1', 'Фантастика')
        assert collector.get_book_genre('Книга№1') == 'Фантастика'

    #3 test
    def test_get_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга№1')
        collector.set_book_genre('Книга№1', 'Фантастика')
        assert collector.get_book_genre('Книга№1') == 'Фантастика'
        assert collector.get_book_genre('Книга2') == None

    #4 test
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Фантастика')

        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Ужасы')

        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга3', 'Фантастика')

        result = collector.get_books_with_specific_genre('Фантастика')
        assert result == ['Книга1', 'Книга3']

        result = collector.get_books_with_specific_genre('Детективы')
        assert result == []
        result = collector.get_books_with_specific_genre('Роман')
        assert result == []

    #5 test (Исправлено: добавлено test_ в название)
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Ужасы')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Детективы')
        result = collector.get_books_genre()
        assert result == {
            'Книга1': 'Ужасы',
            'Книга2': 'Детективы',
        }

    #6 test
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Комедии')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Ужасы')
        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга3', 'Детективы')
        result = collector.get_books_for_children()
        assert result == ['Книга1']

    #7 test
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_book_in_favorites('Книга1')
        favorites = collector.get_list_of_favorites_books()
        assert 'Книга1' in favorites

    #8 test
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_book_in_favorites('Книга1')
        collector.delete_book_from_favorites('Книга1')
        favorites = collector.get_list_of_favorites_books()
        assert 'Книга1' not in favorites

    #9 test
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Книга2')
        collector.add_book_in_favorites('Книга2')
        favorites = collector.get_list_of_favorites_books()
        assert 'Книга2' in favorites