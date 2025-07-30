# FIRSTLY I WAS JUST TO CHECK NAME AND MAIN ATTRIBUTE BUT AFTER A PROJECT I COPY THE ALL THE CONTEXT OF MAIN AND COPY HAER BELOW

# from main import myFun

# myFun()


# MAIN.PY ALL CONTENT

# var inputs from user

# a=int(input("Enter a "))
# b=int(input("Enter b "))
# sum=a+b
# print(sum)

# strings

# name="saqib"
# w=name.startswith("sa")
# name=1
# print(name)
# new_string=name.replace("sa","se")

# string slicing with skipping

# print(name[-5: :2])

# f string
# print(f"starts with {name}")



# lists

# shop=["apples",4,"banana",None,False]
# s=type(shop)
# shop.append("saqib")
# print(shop)
# s=shop.remove("saqib")
# print(s)
# print(shop)

# tuples immutable like strings
# tuple=(1,"saqib",None,False)
# s=tuple*3
# print("saqib" in tuple)


# Dictionary

a={
    "key": 32,
    34:"saqib,",
    "list":[1,2,3,4],
    "sd":("w",2,4)
}
# DICTIONARY FUNCTIONS

# a.clear()
# print(a.items())
# print(a.keys())
# print(a.values())

# print(a.items())
# a.update({"list":[1,2,3] , "no":4})
# print(a.items())

# print(a.get("no1"))
# print(a["no1"])

# a_new=a.copy()
# print(a.items())
# print(a_new.items())

# b=a.pop("list")
# print(b)


# b=a.popitem()
# print(b)

s={1,2,3}
s2={3,4,5}
# print(s2,type(s2))

# sets functions

# s.add(0)
# q=s.remove(2)
# print(s.difference(s2))
# s2.difference_update(s)


# Loops

# while Loops
# n=1
# while(n<5):
#     print("hello world")
#     n+=1

# for loop

# list=[3,"saqib",8,"umer",None]
# for i in list:
#     print(i)
    
# range function

# for i in range(1,20,2):
#     # print(i)


# for loop in strings

# name = "saqib"
# for i in name:
#     print(i)

# for loop in tuples

# tuple=("hello",4,5,2,"saqib")
# for i in tuple:
#     print(i)

# table task

# no=int(input("Which Table You Want to Learn : "))
# for i in range(1,11):
#     print(f"{no} * {i} = {no*i}")
# else:
#   print("Task Done")



# factorial task

# no=int(input("enter no : "))
# sum = no
# for i in range(1,no):
#     sum *= i
# print(sum)
# print(5*4*3*2)


# Pattren making using recurrsion
# def pattren(n):
#     if(n==0):
#         print(" ")
#     else:
#        print(f"*" * n) 
#        pattren(n-1)
    


# n1=int(input("enter no : "))
# print(pattren(n1))

# file handling
# write file

para="SAQIB IS GOOD BOY AND GOOD BOY MEANS GOOD BOY WHAT ARE YOU LOOKING FOR NOW! "
# f=open("file.txt","w")
# f.write(para)
# f.close()

# read file

# f=open("file.txt")
# reading=f.read()
# print(reading)
# f.close()

# using with statement for reading and writing file

# with open("file.txt","w") as f:
#     f.write(para)
#     f.close() 


# with open("file.txt","r") as f:
#     reading=f.read()
#     print(reading)
#     f.close()  

# class Employee:
#     company="Microsoft"
    
#     def __init__(self,name,status,salary):
#         self.name=name
#         self.status=status
#         self.salary=salary


#     def show(self):
#         print(f"this function shows the name : {self.name} salary : {self.salary} and the status : {self.status} of the employee")


# class Manager(Employee):

#     def __init__(self,name,status,salary):
#         super(). __init__(name,status,salary)

        
# obj=Manager("saqib","Working",1200000)
# obj.show()




# MULTIPLE INHERITANCE

# class Employee:
#     company="Microsoft"
    
#     def __init__(self,name,status,salary):
#         self.name=name
#         self.status=status
#         self.salary=salary


#     def show(self):
#         print("I am Employee class method")

    

# class Manager():

#     def __init__(self,gender):
#        self.gender=gender
    
    
#     def greet(self):
#         print("I am Manager class method")


# class programmer(Employee,Manager):
#     def __init__(self,name,status,salary,gender,apnavar):
        # Employee.__init__(self,name,status,salary)    # way in which we use the constructor of parent classes
#         Manager.__init__(self,gender)
#         self.apnavar=apnavar
    
#     def welcome(self):
#         print(f"I am programmer class method and our class and inherited variables are\n{self.name}\n {self.status}\n{self.salary}\n{self.gender}\n{self.apnavar}")




# obj=programmer("saqib","Working",1200000,"male","prog_class_var")
# obj.show()
# obj.greet()
# obj.welcome()


    

# MULTI LEVEL INHERITANCE

# class Employee:
#     company="Microsoft"
    
#     def __init__(self,name,status,salary):
#         self.name=name
#         self.status=status
#         self.salary=salary


#     def show(self):
#         print("I am Employee class method")


# class Manager(Employee):

#     def __init__(self,name,status,salary,age):
#         super(). __init__(name,status,salary)
#         self.age=age
    
#     def greet(self):
#         print("I am Manager class method")
    



# class programmer(Manager):
#     def __init__(self,name,status,salary,age,apnavar):
#         super().__init__(name,status,salary,age)    # way in which we use the constructor of parent classes
#         self.apnavar=apnavar
    
#     def welcome(self):
#         print(f"I am programmer class method and our class and inherited variables are\n{self.company}\n{self.name}\n{self.status}\n{self.salary}\n{self.apnavar}")




        
# obj=programmer("saqib","Working",1200000,21,"prog_class_var")
# obj.show()
# obj.greet()
# obj.welcome()
    

# class student:
#     def __init__(self,name):
#         self._name=name
#     @property
#     def name(self):
#         print("getter called" )
#         return self._name
#     @name.setter
#     def name(self,value):
#         print("setter called")
#         if not value:
#             raise  ValueError ("name cannot be empty")
#         self._name=value

# s=student('')
# # print(s.name)

# # s.name="saqib"
# print(s.name)


# DUNDER METHODS

# class Cart:
#     def __init__(self,items=None):
#         self.items=items if items else []
#     def __add__(self,item):
#         return Cart(self.items + [item])
#     def __str__(self):
#         return f"Cart values are {self.items}"


# cart=Cart()
# cart=cart + "Apples"
# cart=cart + "Bannanas"
# cart=cart + "Apricot"
# print(cart)


# TYPES IN PYTHON
# from typing import Tuple,List,Dict,Union


# name : Union[str,int] = "saqib"
# print(name)


# def sum(a:int,b: int)->int:
#     return a+b
# print(sum(3,3))



# MERGE DICTIONARIES

# dict1={"a":1,"b":7}
# dict2={"b":3,"d":4}
# merge=dict1|dict2
# print(merge)


# __NAME__ AND __MAIN__ IN PYTHON

# def myFun():
#     print("hello i am in myFun")
#     if __name__ == "__main__" :
#         print("i dont want to print this in imported file")


# GLOBAL VARIABLES

# a=30
# def sum():
#     global a
#     a=0
#     print(a)
     
# sum()
# print(a)


# MAP,REDUCE,FILTER FUNCTIONS

# from functools import reduce

# list1=[1,2,3,4,5,6]
# sqlist=lambda x:x*x
# print(list(map(sqlist,list1)))



# sum=lambda x,y:x+y
# print(reduce(sum,list1))


# filtering=lambda x: x%2==0 if True else False
# print(list(filter(filtering,list1)))
