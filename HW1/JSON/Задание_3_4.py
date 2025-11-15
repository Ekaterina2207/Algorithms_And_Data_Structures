import json
def find_book(author: str, books: list):
    for book in books:
        if book['author'].lower() == author.lower():
            return book
    return None
with open('books.json', 'r', encoding='UTF-8') as file:
    data = json.load(file)
while True:
    input_author = input('Введите автора: ')
    if input_author.lower() == '':
        break
    result = find_book(input_author, data)
    if result:
        print(result)
    else:
        print('Книга не найдена.')

