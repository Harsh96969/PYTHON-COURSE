# lambda - unnamed function
# list comprehension - list append operation
# |
# generator
# ---------
# |-> function returns an iterator
#                             |-> 1. next(obj)...StopIteration
#                             | <or>
#                             |-> 2. using for loop
#                             | <or>
#                             |-> 3. type cast to list -> list(obj)

def f1():
  yield 10
  yield 10+20
  yield "D1","D2"
  yield "D1",["F1","F2"],["F3","F4"]

print(type(f1))
print(type(f1()))

genObj = f1()
print(next(genObj))
print(next(genObj))
print(next(genObj))
print(next(genObj))
print(next(genObj))

genObj = f1()
for var in genObj:
  print(var)

genObj = f1()
list(genObj)

# map(function,collection) ->generator
list(map(lambda a:a+100,[10,20,30,40,50]))

list(map(lambda a:a,open('emp.csv')))

list(map(lambda a:a.split(','),open('emp.csv')))

import pandas as pd
pd.read_csv('emp.csv')

df = pd.read_csv('emp.csv')
df[['ename','ecity']]

df = pd.read_csv('emp.csv')
df.loc[1:5] # from 1st row to 5th row

df = pd.read_csv('emp.csv')
df.loc[1:5][['ename','ecity']]

# OOPs
# -------
# class
# object
# methods
# inheritance

# class - type
# attributes
class className:
  attributes

# python user defined class is mutable
#                             ---------
# using className - we can access class attributes
#

class product:
  pid = 101
  pcost = 990.32
  pstatus = True

print(type(product))
print(type(int),type(float),type(list),type(bool))

print(product.pid)
print(product.pcost,product.pstatus)

print(product.Pid)

print(Pid) # direct approach

class product:
  pid = 101
  pcost = 990.32
  pstatus = True

print(product.pid)
product.pid = 505 # we can modify an existing attribute - value
print(product.pid)

print(product.vendor)

product.vendor = "cisco" # creating new attribute to an existing class

print(product.vendor)

del(product.pid) # we can delete an existing attribute

class box:
  box_id = 105

print(box.box_id) # 105

box.box_id = 505
print(box.box_id) # 505

box.box_id = 'B123'
print(box.box_id) # 'B123'
print(box.box_id) # 'B123'

print(box.box_id)

'''
     +-------------------+
     | [   ]    [] []    |
     |        (WHITE)    |   <== blueprint sheet - class
     |                   |
     +-------------------+

+--------------+    +--------------+
| [  ]  [ ] [] |    | [ ] [ ] []   |
|   (WHITE)    |    |  (WHITE)     |  .....    Building-N
+--------------+    +--------------+
 Building-1          Building-2
 1st Block           2nd Block
 0x1234              0x4567

'''

class box:
  bid = 101

print(box)
print(box())
print(box())

class box:
  bid = 101


obj1 = box()
obj2 = box()
print(obj1.bid)
print(obj2.bid)

box.bid = 505 # using className
print('')
print(obj1.bid)
print(obj2.bid)

obj1.bid = 'B-123' # object basedinitialization
print(obj1.bid)

print(obj2.bid)

box.bid =303 # using classname

print(obj1.bid)
print(obj2.bid)

obj2.bid = 'B-345' # object based initialization

box.bid = 404
print(obj1.bid)
print(obj2.bid)

'''
>>> class Cname:
...     var = 120
...
>>> obj1 = Cname()
>>> obj2 = Cname()
>>> obj1.var
120
>>> obj2.var
120
>>> obj1.var = 'Data-1'
>>> Cname.var = 230
>>> print(obj2.var,obj1.var)
230 Data-1
>>> obj2.var = 'Data-2'
>>> Cname.var = 350
>>> obj3 = Cname()
>>> print(obj1.var,obj2.var,obj3.var)
Data-1 Data-2 350
>>>
'''

def f1():
  print('Hello')

print(type(f1))

f1()

# f1(10) TypeError: f1() takes 0 positional arguments but 1 was given

class box:
  def f1():
    print('Hello')
obj = box()
print(type(obj.f1))
# obj.f1() TypeError: box.f1() takes 0 positional arguments but 1 was given

# obj.f1() --> f1(obj)
# obj.f1(10,20) -------> f1(obj,10,20)

class box:
  def f1(self):
    print("self=",self)

obj1 = box()
print("obj1=",obj1)
obj1.f1() # f1(obj1)
print('')
obj2 = box()
print("obj2=",obj2)
obj2.f1() # f1(obj2)

class product:
  pcost = 100.0
  def f1(self,pc):
    print("B:",self.pcost) # 100.0
    self.pcost = pc # self.pcost =500

obj1 = product()
print("A:",obj1.pcost)   # 100.0
obj1.f1(500) # f1(obj1,500)
print("C:",obj1.pcost)   # 500

class Enrollment:
  emp_name = ''
  emp_DOB = ''
  emp_Bgroup = ''
  def initialization(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

e1 = Enrollment()
e1.initialization('Anu','1st Jan','A+')

e2 = Enrollment()
e2.initialization('Leo','2nd Feb','O+')

e1.display()

e2.display()

class Enrollment:
  emp_name = ''
  emp_DOB = ''
  emp_Bgroup = ''
  def initialization(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

eobj = Enrollment()
eobj.display()

'''
class DBI:
  def connect(self,...):
    '''DB Connection '''
  def method1(self):
    '''Query1'''
  def method2(self):
    '''Query2'''

obj = DBI()
obj.connect(.....)
obj.method1()

objX = DBI()
objX.method1() <=== in OOPs - Valid Call
         <------------in DB - Error
'''

# Python pre-defined class attributes
#       ------------------------------
#       |-> __<name>__
'''
>> class box:
...     def method1(self):
...         print("This is non-constructor")
...
>>> box()
<__main__.box object at 0x0000022E4C5178C0>
>>>
>>> obj = box()
>>> obj.method1()
This is non-constructor
>>>
>>> class box:
...     def __init__(self):
...         print("This is constructor")
...
>>> box()
This is constructor
<__main__.box object at 0x0000022E4C517CB0>
>>> class box:
...     def __init__(self,a1,a2):
...         print(a1,a2)
...
>>> obj = box(10,20)
10 20
>>> objX = box()
Traceback (most recent call last):
  File "<python-input-15>", line 1, in <module>
    objX = box()
TypeError: box.__init__() missing 2 required positional arguments: 'a1' and 'a2'
>>>
'''

class Enrollment:
  def __init__(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

obj1 = Enrollment('Arun','1st Jan','A+')
obj1.display()

var = 10
print(type(var))

int()

i = int(15)
i

# class int:
#    def __init__(self,a=0):
#       self.a = a

i = 15
j = int(15) # oop style
print(i,type(i))
print(j,type(j))

s1 = 'Hello'
s2 = str('Hello')
print(s1,type(s1))
print(s2,type(s2))

list()

tuple()

dict()

s = set()
print(type(s),len(s))

# __init__
# __del__
# __str__
'''
>>> class box:
...     def method1(self):
...         print("This is non-constructor")
...
>>> box()
<__main__.box object at 0x0000022E4C5178C0>
>>>
>>> var = 10
>>> print(var)
10
>>> del(var)
>>>
>>> class box:
...     def __init__(self):
...         print("Welcome")
...     def __del__(self):
...         print("Thank you")
...         del(self)
...
>>> obj = box()
Welcome
>>> del(obj)
Thank you
>>> obj = box()
Welcome
>>> exit()
Thank you

'''

class box:
  def __init__(self,a):
    self.a = a
  def __str__(self):
    return self.a

obj1 = box('Hello')
str(obj1) # obj1.__str__()

obj2 = box(45)
str(obj2)

class box:
  def __init__(self,a):
    self.a = a
  def __str__(self):
    return str(self.a)

obj2 = box(45)
str(obj2)

class product:
  pid = 101
  pname = 'Laptop'
  def f1(self):
    pass

product.__dict__

class box:
  def __init__(self):
    print("Hello")

obj = box()
obj()
# obj() TypeError: 'box' object is not callable

callable(obj)

def f1():
  print("Hi")

callable(f1)

print(type(f1))

f1() # obj()

f1.__call__()

class box:
  def __init__(self):
    self.a = "Hello"
  def __call__(self):
    return self.a

obj = box()
callable(obj)

obj()

# Inheritance
# --------------
# ISA

class product:
  pname = 'pX'

class customer:
  cname = 'cusA'

objP = product()
print(objP.pname)

# objP.cname # AttributeError: 'product' object has no attribute 'cname'

objC = customer()
print(objC.cname)
#objC.pname AttributeError: 'customer' object has no attribute 'pname'

# class childName(ParentClass):  Vs    def functionName(arguments):
# -----  =======  -----------         ---- ============ ----------
#

class product:
  pname = 'pX'

class customer(product): # single inheritance
  cname = 'cusA'

Cobj = customer()
print(Cobj.pname,Cobj.cname)

class product:
  pname = 'pX'
  pid = 'P123' # product ID

class customer(product): # single inheritance
  cname = 'cusA'
  pid = 45 # pin number

Cobj = customer()
print(Cobj.pname,Cobj.cname)
print(Cobj.pid)

class product:
  pname = 'pX'
  pid = 'P123' # product ID

class customer(product): # single inheritance
  cname = 'cusA'
  pid = 45 # pin number
  var = product.pid # we can access parent class attribute

Cobj = customer()
print(Cobj.pname,Cobj.cname)
print(Cobj.pid)
print(Cobj.var)

class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def report(self):
    print('Customer repot')

Cobj = customer()
Cobj.display()
Cobj.report()

class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')

Cobj = customer()
Cobj.display()
Cobj.display()

class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')
    super().display() # from python 2.7 updated - Invoking parent class display

Cobj = customer()
Cobj.display()

class product:
  def __init__(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')


Cobj = customer()
Cobj.display()

# file: ab.py
# ---------------
class product:
  def __init__(self):
    print('display product details:-')

# file: demo1.py
# --------------------
import ab
class customer(ab.product):
  def display(self):
    print('display customer details:-')
#--------------------------------------------
import demo1
Cobj = demo1.customer()
Cobj.display()

class Pa:
  pass

class Pb():
  pass

class C1(Pa,Pb): # multiple inheritance
  pass

class Pa:
  pass
class Pb(Pa):
  pass
class Pc(Pb):
  pass
# --------------- Multilevel inheritance

# int float ....  - object
#                   -------//class

# python <2.6
class box(object):
  i = 10

class box:
  pass
box.__mro__

class Product:
  pass

class Customer(Product):
  pass

Customer.__mro__

class Pa:
  pass
class Pb(Pa):
  pass
class Pc(Pb):
  pass

Pc.__mro__


def f1(arg):
  def f2(*args,**kwargs):
    arg()
  return f2

def app1():
  print("<h1>App1 features</h1>")

app1=f1(app1)
app1()

@f1
def app2():
  print("This is App2 features")

app2()
'''
app1 = f1(app1)
app1()
'''

app1()


###### End of the day4 ########