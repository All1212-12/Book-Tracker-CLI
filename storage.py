import json
import os


def save_books(books):
    print(os.path.abspath("books.json"))

    with open("books.json", "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

    print("Книги успешно сохранены.")
def load_books():
    try:
        with open("books.json", "r", encoding="utf-8") as f:
            books = json.load(f)

            print("Книги успешно загружены")
            return books 
        
    except FileNotFoundError:
        print("Файл с книгами не найден.")
        return []
    except json.JSONDecodeError:
        print("Файл повреждён")
        return []
    
    




     