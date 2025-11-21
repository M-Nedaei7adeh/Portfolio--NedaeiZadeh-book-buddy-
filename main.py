#mohammad nedaeizadeh
#COMMAND LINE INTERFACE (CLI) FOR BOOKBUDDY

import argparse
from config.logger import get_logger
from models.book import Book
from models.ebook import EBook
from models.audiobook import AudioBook
from services.reading_tracker import add_book, list_books, log_reading, find_book_by_title, get_data_store
from storage.data_exporter import export_json, export_pickle
from typing import Optional

logger = get_logger(__name__)

def prompt_main_menu():
    print("BOOKBUDDY CLI MOCKUP")
    print("WELCOME TO BOOKBUDDY MY FRIEND :D")
    print("TRACK YOUR READING, LOG PROGRESS, AND MANAGE YOUR PERSONAL LIBRARY.")
    print("\nMAIN MENU:")
    print("1. ADD A NEW BOOK")
    print("2. VIEW ALL BOOKS")
    print("3. LOG READING PROGRESS")
    print("4. VIEW READING PROGRESS")
    print("5. EXPORT BOOK DATA")
    print("6. IMPORT BOOK DATA")
    print("7. EXIT")
    choice = input("\nENTER YOUR CHOICE (1-7): ").strip()
    return choice

def handle_add_book():
    print("\n ADD A NEW BOOK")
    title = input("ENTER BOOK TITLE: ").strip()
    author = input("ENTER AUTHOR NAME: ").strip()
    genre = input("ENTER GENRE: ").strip()
    total_pages = input("ENTER TOTAL PAGES: ").strip()
    if not Book.validate_pages(total_pages):
        print("INVALID PAGES VALUE. OPERATION CANCELED.")
        return
    # create Book instance
    book = Book(
        id=str(__import__("uuid").uuid4()),
        title=title,
        author=author,
        genre=genre or "Unknown",
        total_pages=int(total_pages)
    )
    add_book(book)
    print(f" Book '{title}' added successfully!")
    print("Returning to main menu...")

def handle_view_books():
    print("\n YOUR LIBRARY:")
    books = list_books()
    if not books:
        print("NO BOOKS FOUND!!!")
        return
    for i, b in enumerate(books, start=1):
        title = b.get("title")
        author = b.get("author")
        genre = b.get("genre", "")
        pages = b.get("total_pages", 0)
        print(f"{i}. {title} by {author} [{genre}] - {pages} pages")
    print("Returning to main menu...")

def handle_log_progress():
    print("\nLog Reading Progress")
    title = input("Enter book title: ").strip()
    pages = input("Enter pages read: ").strip()
    if not Book.validate_pages(pages):
        print("Invalid pages value. Operation canceled.")
        return
    note = input("Enter notes (optional): ").strip()
    success = log_reading(title=title, pages=int(pages), note=note)
    if success:
        print(" Reading log added!")
    else:
        print("Book not found. Please check the title.")
    print("Returning to main menu...")

def handle_view_progress():
    print("\n Reading Progress:")
    books = list_books()
    if not books:
        print("No books found.")
        return
    for b in books:
        title = b.get("title")
        pages_read = int(b.get("pages_read", 0))
        total = int(b.get("total_pages", 0))
        pct = (pages_read / total * 100) if total else 0
        print(f"{title} - {pages_read}/{total} pages read ({pct:.1f}%)")
    print("RETURNING TO MAIN MENU...")

def handle_export():
    print("\n Export Book Data")
    print("Choose format:")
    print("1. JSON")
    print("2. Pickle")
    choice = input("Enter choice: ").strip()
    filename = input("Enter filename: ").strip()
    data = get_data_store()
    if choice == "1":
        if not filename.lower().endswith(".json"):
            filename += ".json"
        export_json(data, filename)
        print(f" Data exported to '{filename}'")
    elif choice == "2":
        if not filename.lower().endswith(".pkl"):
            filename += ".pkl"
        export_pickle(data, filename)
        print(f" Data exported to '{filename}'")
    else:
        print("INVALID CHOICE BRO!")
    print("RETURNING TO MAIN MENU...")

def main():
    while True:
        choice = prompt_main_menu()
        if choice == "1":
            handle_add_book()
        elif choice == "2":
            handle_view_books()
        elif choice == "3":
            handle_log_progress()
        elif choice == "4":
            handle_view_progress()
        elif choice == "5":
            handle_export()
        elif choice == "6":
            filename = input("ENTER THE FILE NAME TO IMPORT FROM(e.g., import_books.json):")
            from storage.json_handler import import_data
            import_data(filename)
        elif choice == "7":
            print("Goodbye my frieeennndddd :D SEE YOU LATER")
            break
        else:
            print("INVALID CHOICE, PLEASE SELECT 1-7!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

if __name__ == "__main__":
    main()
