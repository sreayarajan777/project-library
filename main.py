
from models.book import Book
from models.member import Member
from models.student import Student
from models.librarian import Librarian

if __name__ == '__main__':
     harrypotter = Book( "Harry Potter","j.k rawling","fantacy")
# See PyCharm help at https://www.jetbrains.com/help/pycharm/

   print(harrypotter.get_isbn())
   print(harrypotter.get_is_issued())
   print(harrypotter.get_title())


   member1=Member("mohan","2234",9878677656)
   print(member1.user_id)
   student1=Student("mohanlal","2235")
   print(student1.name)
   # Student.dummyfunction()
   # print(student1.dummyfunction())


   librarian1=Librarian("mohana","8935")
   print(librarian1.name)

