class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True
        
class Library(): 
     def __init__(self): 
      self.books=[]      
           
     def add_book(self,book):
     
      for b in self.books:
         if b.book_id ==book.book_id:
          print("Book ID already Exists!")
         
          return 
      
      self.books.append(book)  
             
      
      print(f"{book.title} is addded")
     
     def view_books(self):
        
      for b in self.books: 
           
      
       print(f"Book  Id is:{b.book_id}")
       print(f"Title of book is :{b.title}")
       print(f"Author is:{b.author}")
     
      if b.is_available:
         print("Status : Available")
      else:
         print("Status : Issued")    
         
     def search_book(self,book_id):
        for b in self.books:
         if b.book_id==book_id:
          print(f"Book  Id is:{b.book_id}")
          print(f"Title of book is :{b.title}")
          print(f"Author is:{b.author}")
              
          if b.is_available:
                  print("Status : Available")
          else:
                  print("Status : Issued")  
         return b 
        print("Error:Book not Found")       
                          
     def issue_book(self,book_id):     
                      
      book=self.search_book(book_id)
        
      if book:
            if book.is_available:
                book.is_available=False
                print("Book is issued successfully")
            else:
                print("Sorry! This Book is already issued")    
                
     def return_book(self,book_id):
                             
      book=self.search_book(book_id)
            
      if book:
                if book.is_available:
                    book.is_available=True
                    print("Book is Returnrd successfully")
                else:
                    print(" This Book is not issued")
        
                     
def main():
 l=Library()
           
 while True:
            print("\n=======LIBRARY MANAGMENT SYSTEM========")     
            print("1. Add Book")  
            print("2.View Book")         
            print("3.Search Book")
            print("4.Issue Book")
            print("5.Return Book")
            print("6.Exits\n")        
                                
            choice=int(input("Enter Choice:")) 
            
            if choice==1:
             book_id=int(input("Enter Book ID :"))    
             title=input("Enter Book Title:")
             author=input("Enter Author name:")
             book=Book(book_id,title,author)
                     
             l.add_book(book)
            
            elif choice==2:
               
             l.view_books()
            
            elif choice==3: 
             book_id=int(input("Enter BookID:"))     
             l.search_book(book_id)  
             
            elif choice==4:
             book_id=int(input("Enter BookID:"))       
             l.issue_book(book_id)  
                                
            elif choice==5:
             book_id=int(input("Enter BookID:"))      
             l.return_book(book_id)  
                   
            elif choice==6:
             break 
        
            else:
             print("Invalid choice")
             break
main()        