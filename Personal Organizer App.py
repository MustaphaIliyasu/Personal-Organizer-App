import random
import os

tasks = [] 
def add_task():
    task = input("Enter a Task: ")
    tasks.append({"task": task, "done": False})
    print("Task added sucessfully")
        
       
def view_tack():
    if not tasks:
        print("No task available")
    for i, t in enumerate(tasks,1):
        status = '' if t["done"] else "Exit"
        print(f"{i}.{[tasks]} {[status]}")
        
            
def mark_task_complete():
    view_tack()
    try:
        choice = int(input("Enter a task number to mark completed: "))
        tasks[choice, -1]['done'] = True
        print("task added susessfully")
    except:
        print("Invalid number")
        

contact = {}

def add_contact():
    name = input("Enter name: ")
    phone = int(input("Enter phone: "))
    contact[name] = phone
    print("contact added")
    
    
def view_contact():
    if not contact:
        print("No cantact found")
    for name, phone in contact.items():
        print(f"{name}: {phone}")
        
def search_contact():
        name = input("Enter name to search: ")
        if name in contact:
            print(f"{name}: {contact[name]}")
        else:
            print("Contact not found")
            
books = []
           
def add_book():
    title = input("Enter a book title: ")
    author = input("Enter author")
    book_id = random.randint(100,1000)
    books.append({"id": book_id, "title": title, "author": author, "borrowed": False})
    print(f"{title} added with id {book_id}")
    

def view_books():
    if not books:
        print("No book in library. ")
    for b in books:
        status = "Borrowed" if b["borrowed"] else "Available"
        print(f"id: {b['id']} | {b['title']} by {b['author']} [{status}]")
    
    
def borrow_book():
    view_books()
    try:
        book_id = int(input("Enter book id to borrowed"))
        for b in books:
            if b['id'] == book_id and not b['borrowed']:
                b['borrowed'] = True
                print(f"you have borrowed '{b['title']}'")
                return
        print("book not fount or already borrowed")
    except:
        print("Invalid input")
        
        
def return_book():
        try:
            book_id = int(input("Enter book ID to return: ")) 
            for b in books:
                if b['id'] == book_id and b['borrowed']:
                    b['borrowed'] = False
                    print(f"You returnde '{b['title']}'")
                    return
                print("Book not found or not borrowed")    
        except:
            print("Invalide input")
        
        
def student_grade():
    scores = []
    subjects = int(input("How many subjects? "))
    for i in range(subjects):
        score = float(input(f"Enter score for subject {i+1}: "))
        scores.append(score)
        
    avg = sum(score) / len(score)
    print(f"Average Score: {avg:.2f}")
    
    if avg >= 70:
        grade = 'A' 
    elif avg >= 60:
        grade = 'B'
    elif avg >= 50:
        grade = 'C'
    else:
        grade = 'F'
        
    print(f"Final Grade: {grade}")
    
    
def main():
    while True:
        print("\n Personal Oganizer App")
        print("1. Manage Tasks")
        print("2. Manage Contact")
        print("3. Mmanage Library")
        print("4. Student Grades")
        print("5. Exit")


        choice = input("Enter your choice")
        
        if choice == '1':
            print("\n****** Tasks Manager ******")
            print("1. Add task")
            print("2. View Task")
            print("3. Mark Task Coplete")
            sub = input("Choose: ")
            if sub == '1': add_task()
            elif sub == '2': view_tack()
            elif sub == '3': mark_task_complete
        elif choice == '2':
            print("\n****** Contact Book ******")
            print("1. Add Contact")
            print("2. View contact")
            print("3. Search Contact") 
            sun = input("Choose: ") 
            if sub == '1': add_contact()
            elif sub == '2': view_contact()
            elif sub == '3': search_contact()  
        elif choice == 3:
            print("\n****** Library ******")
            print("1. Add Book")
            print("2. View Book")
            print("3. Borrow Book") 
            print("4. Return Book")
            sun = input("Choose: ") 
            if sub == '1': add_book()
            elif sub == '2': view_books()
            elif sub == '3': borrow_book()
            elif sub == '4': return_book()
            
        elif choice == '4':
            student_grade()
            
        elif choice == '5':
            print("Goodbye")
            break
        else:
            print("Invalide choice")
            
        
if __name__ == "__main__":
    main()







