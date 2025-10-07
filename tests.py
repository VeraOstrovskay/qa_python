import pytest

from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    # тестируем метод _init_ (тестируем, что books_genre пустой словарь)
    def test_init_books_genre_no_data_empty(self, collector):

        assert collector.books_genre == {} 

    # тестируем метод _init_ (тестируем, что favorites пустой список )
    def test_init_favorites_no_data_empty(self, collector):

        assert collector.favorites == []

    # тестируем добавление книги с валидным названием
    def test_add_new_book_valid_name_and_book_add(self, collector):
        collector.add_new_book('Пикник на обочине')
 
        assert collector.books_genre  == {'Пикник на обочине':''}
 
    # тестируем добавление книг с невалидными данными
    @pytest.mark.parametrize("name, expected_count", [
            ('Пикник на обочине', 1),  # Проверка при добавлении книги, которая уже есть в коллекции
            ('', 1),        # Проверка при пустом названии книги
            ('Маргаритка' * 5, 1) # Проверка при названии книги больше 40 символов длинной
        ])
    def test_add_new_book_not_valid_name_and_book_not_add(self, collector, name, expected_count ):
        collector.add_new_book(name)
        collector.add_new_book('Пикник на обочине')

        assert collector.books_genre == {'Пикник на обочине' : ''}

    # тестируем установку жанра с валидными данными, жанр добавляется
    def test_set_book_genre_valid_genre_book_added(self, collector):
        book, genre = ('Пикник на обочине', 'Фантастика')
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)

        assert collector.books_genre == {book: genre}

    # тестируем установку жанра с невалидными данными, жанр не добавляется
    @pytest.mark.parametrize('name, genre', [
        ('Маша и медведь', 'Сказки'), # Жанр не существует
        ('Шрек', 'Мультфильмы'),       # Книга не существует
        ('', 'Детективы')              # Название книги не указано
    ])
    def test_set_book_genre_not_valid_genre_book_not_added(self, collector, name, genre):
        collector.add_new_book('Маша и медведь')
        collector.set_book_genre(name, genre)

        assert collector.books_genre == {'Маша и медведь': ''}

    # тестируем получение жанра книги по её имени
    def test_get_book_genre_one_book_genre_getted(self, collector):
        book, genre = ('Пикник на обочине', 'Фантастика')
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)

        assert collector.get_book_genre(book) == 'Фантастика'

    #  тестируем вывод списка книг с определённым жанром, валидные данные
    def test_get_books_with_specific_genre_valid_genre_books_shows(self, collector):
        books = [
            ['Пикник на обочине', 'Фантастика'],
            ['Трудно быть богом', 'Фантастика'],
            ['Оно', 'Ужасы']
        ]
        for i in books:
            collector.add_new_book(i[0])
            collector.set_book_genre(i[0], i[1])

        assert collector.get_books_with_specific_genre('Фантастика') == ['Пикник на обочине', 'Трудно быть богом']

    #  тестируем вывод списка книг с определённым жанром, невалидные данные
    @pytest.mark.parametrize('genre', [
        ('Сказки'),           # Жанр не существует
        ('Комедии'),          # Книг жанра нет в коллекции
        ('')                  # Жанр не указан
    ])
    def test_get_books_with_specific_genre_not_valid_genre_(self, collector, genre):
        books = [
            ['Пикник на обочине', 'Фантастика'],
            ['Трудно быть богом', 'Фантастика'],
            ['Оно', 'Ужасы']
        ]
        for i in books:
            collector.add_new_book(i[0])
            collector.set_book_genre(i[0], i[1])

        assert collector.get_books_with_specific_genre(genre) == []

    # тестируем получение словаря books_genre
    def test_get_books_genre_three_books_added_books_in_glossary(self, collector):
        books = [
            ['Пикник на обочине', 'Фантастика'],
            ['Трудно быть богом', 'Фантастика'],
        ]
        for i in books:
            collector.add_new_book(i[0])
            collector.set_book_genre(i[0], i[1])

        assert collector.get_books_genre() == {'Пикник на обочине': 'Фантастика',
                                             'Трудно быть богом': 'Фантастика',
                                            }

    # тестируем возврат книг подходящих детям
    def test_get_books_for_children_shows_only_children_books(self, collector):
        books = [
            ['Пикник на обочине', 'Фантастика'],
            ['Трудно быть богом', 'Фантастика'],
            ['Царевна-лягушка', 'Мультфильмы'],
            ['Оно', 'Ужасы'],
            ['Убийство в спальном вагоне', 'Детектив']
        ] 
        for i in books:
            collector.add_new_book(i[0])
            collector.set_book_genre(i[0], i[1])

        assert collector.get_books_for_children() == ['Пикник на обочине', 'Трудно быть богом', 'Царевна-лягушка']

     # тестируем добавление книги в Избранное
    def test_add_book_in_favorites_three_books_and_book_added(self, collector):
        books = [
            ['Пикник на обочине', 'Фантастика'],
            ['Трудно быть богом', 'Фантастика'],
            ['Царевна-лягушка', 'Мультфильмы'],
            ['Оно', 'Ужасы'],
            ['Убийство в спальном вагоне', 'Детектив']
        ] 
        for i in books:
            collector.add_new_book(i[0])
            collector.set_book_genre(i[0], i[1])
        collector.add_book_in_favorites('Трудно быть богом')
        collector.add_book_in_favorites('Пикник на обочине')
        assert collector.favorites == ['Трудно быть богом', 'Пикник на обочине']

    # тестируем удаление книги из избранного
    def test_delete_book_from_favorites_two_books_added_one_deleted_one_book_left(self, collector):
        books = [
            ['Пикник на обочине', 'Фантастика'],
            ['Трудно быть богом', 'Фантастика'],
            ['Царевна-лягушка', 'Мультфильмы'],
            ['Оно', 'Ужасы'],
            ['Убийство в спальном вагоне', 'Детектив']
        ] 
        for i in books:
            collector.add_new_book(i[0])
            collector.set_book_genre(i[0], i[1])
        collector.add_book_in_favorites('Трудно быть богом')
        collector.add_book_in_favorites('Царевна-лягушка')
        collector.delete_book_from_favorites('Трудно быть богом')
        assert collector.favorites == ['Царевна-лягушка']

    # тестируем получение списка избранных книг
    def test_get_list_of_favorites_books_two_books_added_favorites_books_returned(self, collector):
        books = [
            ['Пикник на обочине', 'Фантастика'],
            ['Трудно быть богом', 'Фантастика'],
            ['Царевна-лягушка', 'Мультфильмы'],
            ['Оно', 'Ужасы'],
            ['Убийство в спальном вагоне', 'Детектив']
        ]
        for i in books:
            collector.add_new_book(i[0])
            collector.set_book_genre(i[0], i[1])
        collector.add_book_in_favorites('Трудно быть богом')
        collector.add_book_in_favorites('Царевна-лягушка')
        assert collector.get_list_of_favorites_books() == ['Трудно быть богом', 'Царевна-лягушка']

                