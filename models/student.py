from models.member import Member
#student class is  a child class of member class
class Student(Member):#child(parent)
    def __init__(self,name,user_id,phone_num):
        super().__init__(name, user_id)
        self.phone_num = phone_num

        #overriding the parent function
    def display_role(self):

        print("this is a child class refer to a student")

    # def dummyfunction(self):
    #     print('theres nothing here')