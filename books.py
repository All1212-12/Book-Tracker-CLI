from storage import save_books

def add_book(books):
    title = input("Введите название: ")
    author = input("Введите автора: ")
    try:
        pages = int(input("Введите количество страниц: "))
        if pages <= 0:
            print("Количество страниц должно быть больше нуля")
            return
        book = {
            "title": title,
            "author": author, 
            "pages": pages,
            "current_page": 0,
            "status": "Не начата"  
        }
    except ValueError:
        print("Пожалуйста, введите количество страниц числом. ")
        return

    books.append(book)
    save_books(books)

def show_books(books):
    if not books:
        print("Список пуст")
        return 
    
    for book in books:
        print_book(book)

def print_book(book):
    print(f"Название: {book['title']}, Автор: {book['author']}, Страницы: {book['pages']}, Страница на котрой вы закончили: {book['current_page']}, Статус: {book['status']}")
def search_book_by_author(books):
    found = False
    user_author = input("Введите автора книги: ").lower().strip()
    if books:
        for book in books:
            if user_author in book['author'].lower():
                print_book(book)
                found = True

        if not found:
            print("Книга с таким автором не найдена.")
    else:
        print("Список книг пуст.")
def count_books(books):
    return len(books)
def show_books_with_number(books):
    if not books:
        print("Список книг пуст")
        return
    for i, book in enumerate(books):
        print(f"{i + 1}. ", end="")
        print_book(book)

def delete_books(books):
    if books:
        show_books_with_number(books)
        try:
            user_num = int(input("Ведите номер книги, которую хотите удалить: "))
        except ValueError:
            print("Введите число, пожалуйста: ")
            return
        if 1 <= user_num <= len(books):
            book = books[user_num - 1]
            del books[user_num - 1]
            print(f"Книга {book['title']} успешно удалена.")
        else:
            print("Книги с таким номером не существует.")
    else:
        print("Список книг пуст.")
    save_books(books)
def update_book_pages(books):
    user_title = input("Введите название нужной вам книги: ").strip().lower()
    if books:
        found = False
        for book in books:
            if book['title'].strip().lower() == user_title:
                found = True
                print_book(book)
                    
                try:
                    new_pages = int(input("Введите новое количество страниц: "))
                    if new_pages <= 0:
                        print("Количество страниц должно быть больше  нуля.")
                        return
                    book['pages'] = new_pages

                    if book['current_page'] > new_pages:
                        book['current_page'] = new_pages
                        book['status'] = "Прочитано"  
                    save_books(books)

                    print(f"Страницы вашей книги {book['title']} успешно изменены.")
                    return

                except ValueError:
                    print("Пожалуйста, введи новое количество страниц числом.")
                    return 

        if not found:
            print("Книга не найдена")
    else:
        print("Список книг пуст")
def update_book_title(books):
    if books:
        show_books_with_number(books)
        try:
            user_num = int(input("Введите номер книги, которую хотите изменить: "))
            if 1 <= user_num <= len(books):
                new_title = input("Введите новое название вашей книги: ")
                book = books[user_num - 1]
                book['title'] = new_title
                save_books(books)
                print(f"Название вашей книги {book['title']} успешно изменено.")
                return
            else:
                print("Книги с таким номером не существует.")
    
        except ValueError:
            print("Пожалуйста, введите номер книги которую хотите изменить числом")
            return
    else:
        print("Список книг пуст")
def update_reading_progress(books):
    if books: 
        show_books_with_number(books)
        try:
            user_book = int(input("Введите номер книги, которой хотите добавить прогресс: "))
            if 1 <= user_book <= len(books):
                try:
                    user_current_page = int(input("Введите страницу на которой вы остановились: "))
                    book = books[user_book - 1]
                    if user_current_page < 0:
                        print("Введите число не меньше нуля: ")
                        return
                    elif user_current_page > book['pages']:
                        print("Введите число, которое меньше количества страниц вашей книги: ")
                        return
                    book['current_page'] = user_current_page
                    if user_current_page == 0:
                        book['status'] = "Не начата"
                    elif user_current_page == book['pages']:
                        book['status'] = "Прочитано"
                    else:
                        book['status'] = "Читаю"
                    save_books(books)

                    print(f"Страницы и статус вашей книги {book['title']}  успешно изменены.")

                    return
                except ValueError:
                    print("Пожалуйста, введите страницу на котрой вы остановились в виде числа: ")
                    return
            else:
                print("Книга с таким номером не найдена.")
        except ValueError:
            print("Введите номер книги числом: ")
            return
    else:
        print("Список книг пуст.")
            


    
        





        
    
            

