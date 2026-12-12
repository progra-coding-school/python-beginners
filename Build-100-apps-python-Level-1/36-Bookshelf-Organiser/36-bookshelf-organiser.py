books=[
    {"title":"Malgudi Days","author":"R. K. Narayan","year":1943},
    {"title":"The Jungle Book","author":"Rudyard Kipling","year":1894},
    {"title":"Wings of Fire","author":"A. P. J. Abdul Kalam","year":1999},
    {"title":"Swami and Friends","author":"R. K. Narayan","year":1935},
    {"title":"Grandma's Bag of Stories","author":"Sudha Murty","year":2012}
]

def get_title(book):
    return book["title"]

def get_author(book):
    return book["author"]

def get_year(book):
    return book["year"]

def show_books(book_list):
    print()
    print("No.  "+"Title".ljust(28)+"Author".ljust(24)+"Year")
    number=1
    for book in book_list:
        print(str(number).ljust(5)+book["title"].ljust(28)+book["author"].ljust(24)+str(book["year"]))
        number=number+1
    print("Total books :",len(book_list))


print("=== Class Library Bookshelf Organiser ===")

choice=""

while choice!="7":
    print()
    print("1. Show all books")
    print("2. Sort by title (A to Z)")
    print("3. Sort by author (A to Z)")
    print("4. Sort by year (newest first)")
    print("5. Find books by an author")
    print("6. Add a new book")
    print("7. Exit")
    choice=input("Enter your choice (1-7) : ")

    if choice=="1":
        show_books(books)
    elif choice=="2":
        show_books(sorted(books,key=get_title))
    elif choice=="3":
        show_books(sorted(books,key=get_author))
    elif choice=="4":
        show_books(sorted(books,key=get_year,reverse=True))
    elif choice=="5":
        search=input("Enter the author's name (or part of it) : ").strip().lower()
        found=[]
        for book in books:
            if search!="" and search in book["author"].lower():
                found.append(book)
        if len(found)==0:
            print("No books found by that author.")
        else:
            show_books(found)
    elif choice=="6":
        title=input("Title : ").strip()
        author=input("Author : ").strip()
        year=input("Year : ").strip()
        if title=="" or author=="":
            print("Title and author cannot be empty!")
        elif year.isdigit()==False:
            print("Invalid year! Please type the year in numbers.")
        else:
            books.append({"title":title,"author":author,"year":int(year)})
            print("Added! The library now has",len(books),"books.")
    elif choice=="7":
        print("The bookshelf is tidy. Happy reading!")
    else:
        print("Invalid choice! Please enter a number from 1 to 7.")
