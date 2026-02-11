# # class Dresses :
# #   def __init__(self, name , product , price):
# #     self.name = name
# #     self.product = product
# #     self.price = price

# # lady_1 = Dresses("Kumkum", "saree", 5000)
# # lady_2 = Dresses("kajal", "lehenga", 10000)
# # lady_3 = Dresses("Siya", "gown", 15000)

# # print(lady_1.name)
# # print(lady_2.product)
# # print(lady_3.price)

# class Dresses :
#       def __init__(self, first , last , product , price):
#         self.first = first
#         self.last = last
#         self.product = product
#         self.price = price
#         self.email = first + last + "@gmail.com" #or f'{first}.{last}@gmail.com'
        
#       def full_name(self):
#           return '{} {} price of product is {}'.format(self.first,self.last,self.price)
# lady_1 = Dresses("Kumkum", "chaubey", "saree", 5000)
# lady_2 = Dresses("kajal", "soni", "lehenga", 10000)
# lady_3 = Dresses("Siya", "sharma", "gown", 15000)

# print(lady_1.email)
# print(lady_2.email)
# print(lady_3.email)
# print(lady_2.product)
# print(lady_3.price)
# print(lady_1.full_name())
# print(lady_2.full_name())
# print(lady_3.full_name())

class Student:
  def __init__(self, name , marks) :
      self.name = name
      self.marks = marks  
      
  def result(self):
    if self.marks >= 60:
        return "pass"
    else:
        return "below avg"
s=Student("Anushka", -55)
print(s.result())
students =[
    Student("Anshu", 85),
    Student("Anushka", -55), #exam me negative marking tha to marks negative ho gaye
    Student("Aniket", 70)
]  
for s in students:
      if s.marks >= 60:
         print(s.name)