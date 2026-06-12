from datetime import datetime,timedelta

books = []

borrow_records = []

blocked_users = []

def display_book(book):

    availability = (
        "Yes"
        if book["available"]
        else "No"
    )

    print("-" * 50)
    print(f"Book ID: {book['book_id']}")
    print(f"Title: {book['title']}")
    print(f"Author: {book['author']}")

    if book["collection"] is not None:
        print(f"Collection: {book['collection']}")
        print(f"Volume: {book['volume']}")

    print(f"Available: {availability}")


def view_all_books():

    if not books:
        print("No books available.")
        return

    print("\nAll Books")
    print("-" * 50)

    for book in books:
        display_book(book)


def show_available_books():

    found = False

    for book in books:

        if book["available"]:

            found = True

            display_book(book)

    if not found:
        print("No books are currently available.")


def add_book():
    book_id = int(input("Enter Book ID: "))
    title = input("Title: ")
    author = input("Enter Author: ")

    if not books:
        expected_id = 1
    else:
        expected_id = books[-1]["book_id"] + 1

    if book_id != expected_id:
        print(f"Invalid ID. Next ID should be {expected_id}")
        return
    
    collection = input("Collection Namen (press enter if none)")

    if collection == "":
        collection=None

    volume = None

    if collection is not None:
        volume = int(input("Enter Volume Number"))

    new_book = {
        "book_id" : book_id,
        "title" : title,
        "author" : author,
        "collection":collection,
        "volume": volume,
        "available":True
    }
    
    books.append(new_book)

    print("Book Added Successfully!")



def remove_book():

    book_id = int(input("Enter Book ID to remove: ") )

    for record in borrow_records:

        if record["book_id"] == book_id:

            if record["return_date"] is None:

                print("Cannot remove book. It is currently issued.")

            else:

                print("Cannot remove book. Clear borrowing history first.")

            return

    for book in books:

        if book["book_id"] == book_id:

            books.remove(book)

            print(f"Book '{book['title']}' removed successfully." )

            return

    print("Book not found.")



def clear_book_entry():

    if not borrow_records:

        print("No borrowing records found.")
        return

    print("\nBooks With Borrowing History")
    print("-" * 50)

    shown_books = []

    for record in borrow_records:

        book_id = record["book_id"]

        if book_id not in shown_books:

            shown_books.append(book_id)

            for book in books:

                if book["book_id"] == book_id:

                    status = "Returned"

                    for r in borrow_records:

                        if (
                            r["book_id"] == book_id
                            and r["return_date"] is None
                        ):

                            status = "Currently Issued"
                            break

                    print(f"Book ID: {book['book_id']}")
                    print(f"Title: {book['title']}")
                    print(f"Status: {status}")
                    print("-" * 50)


    book_id = int(input("Enter Book ID to clear Borrowing Hostory: "))

    #check active borrow record
    for record in borrow_records:

        if( record["book_id"] == book_id and record["return_date"] is None ):
            print("Cannot clear records. Book is currently issued.")
            return
    
    count_before = len(borrow_records)

    new_records = []

    for record in borrow_records:

        if record["book_id"] != book_id:
            new_records.append(record)
    
    borrow_records.clear()
    borrow_records.extend(new_records)

    removed = count_before - len(borrow_records)

    if removed > 0:
        print(f"Successfully cleared {removed} borrowing record(s) for Book ID {book_id}.")
    else:
        print("No borrowing records found.")



def search_by_title():

    search_text = input( "Enter book title or keyword: ")

    found = False

    for book in books:

        if (
            search_text.lower()
            in book["title"].lower()
        ):

            found = True

            display_book(book)

    if not found:
        print("No matching books found.")



    
def search_by_author():

    search_author = input("Enter author name or keyword: ")

    found = False

    for book in books:

        if (
            search_author.lower()
            in book["author"].lower()
        ):

            found = True

            display_book(book)

    if not found:
        print("No books found for this author.")





def issue_book():

    # Take user name
    user_name = input("Enter your name: ")

    # Check if user is blocked
    if user_name in blocked_users:
        print("You are blocked from borrowing books.")
        return

    # Show available books
    print("\nAvailable Books:")
    show_available_books()

    # Select book
    book_id = int(input("\nEnter Book ID to issue: ") )

    # Find selected book
    selected_book = None

    for book in books:

        if book["book_id"] == book_id:

            selected_book = book
            break

    # Book not found
    if selected_book is None:

        print("Book not found.")
        return

    # Create books_to_issue
    if selected_book["collection"] is not None:

        print(
            f"\nThis book belongs to the "
            f"{selected_book['collection']} collection.")

        print("All volumes will be issued together.")

        books_to_issue = []

        for book in books:

            if (
                book["collection"]
                ==
                selected_book["collection"]
            ):

                books_to_issue.append(book)

    else:

        books_to_issue = [selected_book]

    # Check availability of all books
    for book in books_to_issue:

        if not book["available"]:

            print(
                f"Cannot issue collection. "
                f"'{book['title']}' is currently unavailable."
            )

            return

    # Get today's date
    issue_date = str(
        datetime.today().date()
    )

    # Create borrow records
    for book in books_to_issue:

        record = {
            "book_id": book["book_id"],
            "user_name": user_name,
            "issue_date": issue_date,
            "return_date": None
        }

        borrow_records.append(record)

        # Mark unavailable
        book["available"] = False

    print(
        f"\n{len(books_to_issue)} "
        f"book(s) issued successfully."
    )



def return_book():

    user_name = input("Enter your name: ")

    active_records = []

    # Find all books currently borrowed by user
    for record in borrow_records:

        if (
            record["user_name"] == user_name
            and record["return_date"] is None
        ):

            active_records.append(record)

    if not active_records:

        print("No borrowed books found.")

        return

    print( f"\nBooks currently borrowed by {user_name}:" )

    # Display borrowed books
    for record in active_records:

        for book in books:

            if (
                book["book_id"]
                ==
                record["book_id"]
            ):

                display_book(book)

    book_id = int(input("\nEnter Book ID to return: " ))

    selected_book = None

    for book in books:

        if book["book_id"] == book_id:

            selected_book = book
            break

    if selected_book is None:

        print("Book not found.")
        return

    # Collection handling
    if selected_book["collection"] is not None:

        print(
            f"\nThis book belongs to the "
            f"{selected_book['collection']} collection."
        )

        print("All volumes will be returned together.")

        books_to_return = []

        for book in books:

            if (
                book["collection"]
                ==
                selected_book["collection"]
            ):

                books_to_return.append(book)

    else:

        books_to_return = [selected_book]

    today = str(
        datetime.today().date()
    )

    user_blocked = False

    for book in books_to_return:

        for record in borrow_records:

            if (
                record["book_id"]
                ==
                book["book_id"]
                and
                record["user_name"]
                ==
                user_name
                and
                record["return_date"]
                is None
            ):

                record["return_date"] = today

                issue_date = datetime.strptime(
                    record["issue_date"],
                    "%Y-%m-%d"
                )

                return_date = datetime.strptime(
                    today,
                    "%Y-%m-%d"
                )

                days_borrowed = (
                    return_date
                    -
                    issue_date
                ).days

               

                if days_borrowed > 14:

                    user_blocked = True

        book["available"] = True

    if (
        user_blocked
        and
        user_name not in blocked_users
    ):

        blocked_users.append(user_name)

        print("\nUser blocked for late return.")

    print(
        f"\n{len(books_to_return)} "
        f"book(s) returned successfully."
    )





def view_borrowed_books():

    found = False

    print("\nCurrently Borrowed Books")

    print("-" * 80)

    for record in borrow_records:

        if record["return_date"] is None:

            found = True

            for book in books:

                if (
                    book["book_id"]
                    ==
                    record["book_id"]
                ):

                    issue_date = datetime.strptime(
                        record["issue_date"],
                        "%Y-%m-%d"
                    )

                    due_date = (
                        issue_date
                        +
                        timedelta(days=14)
                    )

                    due_date = due_date.strftime(
                        "%Y-%m-%d"
                    )

                    print( f"Book ID: {book['book_id']}")

                    print(f"Title: {book['title']}")

                    print( f"User: {record['user_name']}")

                    print( f"Issue Date: {record['issue_date']}")

                    print(f"Due Date: {due_date}")

                    print("-" * 80)

    if not found:

        print("No books are currently borrowed.")


def view_blocked_users():

    if not blocked_users:

        print("No blocked users.")
        return

    print("\nBlocked Users")
    print("-" * 50)

    for user in blocked_users:

        print(user)


def unblock_user():

    if not blocked_users:

        print("No blocked users.")
        return

    print("\nBlocked Users")
    print("-" * 50)

    for user in blocked_users:

        print(user)

    user_name = input( "\nEnter user name to unblock: ")

    if user_name in blocked_users:

        blocked_users.remove(user_name)

        print( f"{user_name} has been unblocked.")

    else:

        print("User not found in blocked list.")



def admin_menu():

    while True:

        print("\n" + "=" * 50)
        print("Admin Menu")
        print("=" * 50)

        print("1. Add Book")
        print("2. Remove Book")
        print("3. Clear Entry For Book")
        print("4. View Borrowed Books")
        print("5. View All Books")
        print("6. View Blocked Users")
        print("7. Update Blocked User Status")
        print("8. Back")

        choice = input( "\nEnter your choice: " )

        if choice == "1":

            add_book()

        elif choice == "2":

            remove_book()

        elif choice == "3":

            clear_book_entry()

        elif choice == "4":

            view_borrowed_books()

        elif choice == "5":

            print("Option 5 selected")
            view_all_books()

        elif choice == "6":

           view_blocked_users()

        elif choice == "7":

            unblock_user()

        elif choice == "8":

            break

        else:

            print("Invalid choice.")


def user_menu():

    while True:

        print("\n" + "=" * 50)
        print("User Menu")
        print("=" * 50)

        print("1. Search By Title")
        print("2. Search By Author")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Back")

        choice = input( "\nEnter your choice: ")

        if choice == "1":

            search_by_title()

        elif choice == "2":

            search_by_author()

        elif choice == "3":

            issue_book()

        elif choice == "4":

            return_book()

        elif choice == "5":

            break

        else:

            print("Invalid choice." )

def main_menu():

    while True:

        print("\n" + "=" * 50)
        print("Library Management System")
        print("=" * 50)

        print("1. Admin Menu")
        print("2. User Menu")
        print("3. Exit")

        choice = input( "\nEnter your choice: ")

        if choice == "1":

            admin_menu()

        elif choice == "2":

            user_menu()

        elif choice == "3":

            print("Thank you for using the Library Management System.")

            break

        else:

            print("Invalid choice." )
        
main_menu()