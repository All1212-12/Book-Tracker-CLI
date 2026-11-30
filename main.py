from books import add_book, show_books, search_book_by_author, count_books, delete_books, update_book_pages, update_book_title, update_reading_progress
from storage import save_books, load_books

books = load_books()

while True:
    print("\n1. Добавить книгу")
    print("2. Показать книги")
    print("3. Выход")
    print("4. Найти книгу по автору")
    print("5. Показать количество книг")
    print("6. Удаление книги")
    print("7. Загрузить книги")
    print("8. Изменить страницы книги")
    print("9. Изменить название книги")
    print("10. Добавить прогресс чтения книги")
    choice = input("Выберите действие: ")

    if choice == "1":
        add_book(books)

    elif choice == "2":
        show_books(books)

    elif choice == "3":
        print("До свидания!")
        break
    elif choice == "4":
        search_book_by_author(books)
    elif choice == "5":
        print(f"Ваше количество книг: {count_books(books)}")
    elif choice == "6":
        delete_books(books) 
    elif choice == "7":
        books = load_books()
        print("Книги успешно загружены")
    elif choice == "8":
        update_book_pages(books)
    elif choice == "9":
        update_book_title(books)
    elif choice == "10":
        update_reading_progress(books)
    else:
        print("Такого пункта меню не существует")
        

        


