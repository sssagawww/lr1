from csv import reader
from random import randint


class Book:
    def __init__(self, isbn, title, author, year, publisher, downloads, price):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year
        self.publisher = publisher
        self.downloads = downloads
        self.price = price

    def __str__(self) -> str:
        return ', '.join(vars(self).values())


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    # Поиск названия по количеству символов в нем
    def search_by_title_length(self, length):
        if len(self.books) == 0:
            return 0
        count = 0
        for cur_book in self.books:
            if len(cur_book.title) > length:
                count += 1
        return count

    # Поиск строки без учета размера букв
    @staticmethod
    def find_string_index(line, string):
        string = string.lower()
        index = string.find(line.lower())
        return index

    # Поиск автора
    def search_by_author(self, searched_author):
        if len(self.books) == 0:
            return []

        res = []
        for cur_book in self.books:
            if self.find_string_index(searched_author, cur_book.author) != -1:
                res.append(cur_book)
        return res

    # Создание библиографических ссылок
    def generate_links(self):
        output_file = open('result.txt', 'w')
        nums = [randint(0, len(self.books)) for _ in range(20)]
        for num, i in enumerate(nums):
            output_file.write(f'{num + 1}. {self.books[i].author}. {self.books[i].title} - {self.books[i].year}\n')
        output_file.close()
        print("Файл создан!")

    # Вывод списка издательств без повторений
    def print_publishers(self):
        publishers = set([book.publisher for book in self.books])
        print("Список издательств")
        for num, p in enumerate(publishers):
            print(num + 1, p)

    # Вывод самых популярных книг (самых скачиваемых)
    def print_popular_books(self):
        pop_books = [[int(book.downloads), f'{book.author}. {book.title} - {book.downloads} скачиваний'] for book in
                     self.books]
        pop_books.sort(reverse=True)
        for i in range(20):
            print(pop_books[i][1])


library = Library()

# Считывание таблицы из файла
try:
    with open('books-en.csv', 'r', errors='ignore') as file:
        file_reader = reader(file, delimiter=';')
        next(file_reader)
        for row in file_reader:
            library.add_book(Book(*row))
except FileNotFoundError:
    print("Файл не найден!")

# Вывод количества книг с названием длиной более 30 символов
found_titles = library.search_by_title_length(30)
print(f'Длина название больше 30 символов у {found_titles} строк.')

# Поиск по автору
search_line = input('Введите автора: ')
search_price = 200
found_authors = library.search_by_author(search_line)
amount = 0
for cur_book in found_authors:
    if float(cur_book.price) > 200:
        print(f'Книга: {cur_book.title}, {cur_book.author}, цена: {cur_book.price}')
        amount += 1
if amount == 0:
    print("С ценой больше 200 ничего не найдено!")
else:
    print('Найдено позиций: ', amount)

# Создание библиографических ссылок
library.generate_links()

# Вывод списка издательств без повторений
library.print_publishers()

# Вывод самых популярных книг (самых скачиваемых)
library.print_popular_books()
