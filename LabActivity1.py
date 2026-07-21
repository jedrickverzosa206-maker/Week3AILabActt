def check_borrowing(overdue_books, status):
    if overdue_books == "yes" or overdue_books == "Yes":
        return "Not allowed: overdue books"
    elif status == "suspended" or status == "Suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"

total_allowed = 0

while True:
    name = input("Enter student name (or 'exit' to stop): ")
    
    if name == "exit" or name == "EXIT":
        break
    
    overdue = input("Does the student have overdue books? (yes/no): ")
    status = input("Enter student status (active/suspended): ")
    books = input("How many books do they want to borrow? ")
    
    result = check_borrowing(overdue, status)
    
    if result == "Borrowing allowed":
        books_num = int(books)
        
        if books_num > 3:
            print("Warning: maximum allowed is 3 books. Borrowing has been capped at 3.")
            books_num = 3
        
        print(name + " : " + result + ". Books approved: " + str(books_num))
        total_allowed = total_allowed + 1
    else:
        print(name + " : " + result)

print("Total students successfully allowed to borrow books: " + str(total_allowed))