import functions

books = []
file = "books.json"

try:
    books = functions.json_imple.read(file)
except FileNotFoundError:
    functions.json_imple.write(file,books)
except:
    print("We are solving there problems\n")

while True:
    try:
        system = int(input("1 - Add a book\n2 - Search a book\n3 - Change status\n4 - Delete a book\n5 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 5:
            print("Enter a valid value\n")
        else:
            if system == 1:
                books_title = input("Enter the title of the book: ").lower()
                search, i = functions.ver.search(books,"title",books_title)
                if search:
                    print("There is another book with the same name\n")
                else:
                    books_author = input("Enter the author of the book: ")
                    books_year = input("Enter the year of publication: ")
                    functions.books.add(books,books_title,books_author,books_year)
            elif system == 2:
                if functions.ver.not_empthy(books):
                    books_title = input("Enter the title of the book: ").lower()
                    search, i = functions.ver.search(books,"title",books_title)
                    if search:
                        functions.books.find(books,i)
                        print("")
                    else:
                        print(i)
            elif system == 3:
                if functions.ver.not_empthy(books):
                    books_title = input("Enter the title of the book: ").lower()
                    search, i = functions.ver.search(books,"title",books_title)
                    if search:
                        functions.books.update_status(books,i)
                    else:
                        print(i)
            elif system == 4:
               if functions.ver.not_empthy(books):
                    books_title = input("Enter the title of the book: ").lower()
                    search, i = functions.ver.search(books,"title",books_title)
                    if search:
                        functions.books.remove(books,i)
                    else:
                        print(i)
            else:
                functions.json_imple.write(file,books)
                break
    except:
        print("Enter a valid value\n")