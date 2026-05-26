from datetime import datetime

books = [
    {
        "title": "Python Basics",
        "author": "John",
        "isbn": "111",
        "available": True
    },

    {
        "title": "Data Science",
        "author": "David",
        "isbn": "222",
        "available": True
    }
]

borrowed = {}


def show_books():
    print("\nBOOK LIST")

    for b in books:
        status = "Available" if b["available"] else "Borrowed"

        print(
            f"{b['title']} | "
            f"{b['author']} | "
            f"{b['isbn']} | "
            f"{status}"
        )


while True:

    print("\n===== LIBRARY MENU =====")
    print("1.Search Book")
    print("2.Checkout Book")
    print("3.Return Book")
    print("4.View Books")
    print("5.Exit")

    choice = input("Enter choice: ")

    # Search
    if choice == "1":

        key = input(
            "Enter title/author/isbn: "
        ).lower()

        found = False

        for b in books:

            if (
                key in b["title"].lower()
                or
                key in b["author"].lower()
                or
                key in b["isbn"]
            ):

                print(
                    b["title"],
                    "-",
                    b["author"]
                )

                found = True

        if not found:
            print("Book not found")


    # Checkout
    elif choice == "2":

        isbn = input(
            "Enter ISBN: "
        )

        user = input(
            "Borrower name: "
        )

        for b in books:

            if (
                b["isbn"] == isbn
                and
                b["available"]
            ):

                b["available"] = False

                borrowed[isbn] = {
                    "user": user,
                    "date": datetime.now()
                }

                print("Book issued")
                break

        else:
            print("Unavailable")


    # Return
    elif choice == "3":

        isbn = input(
            "Enter ISBN: "
        )

        if isbn in borrowed:

            days = (
                datetime.now()
                -
                borrowed[isbn]["date"]
            ).days

            fine = 0

            if days > 7:
                fine = (
                    days-7
                ) * 10

            for b in books:

                if b["isbn"] == isbn:
                    b["available"] = True

            del borrowed[isbn]

            print(
                "Returned"
            )

            print(
                "Fine: Rs",
                fine
            )

        else:
            print(
                "Invalid ISBN"
            )


    elif choice == "4":
        show_books()

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid choice")