
#Recap - dict
d = {'K1':'V1','K2':'V2'}
print(d['K1'])
print(d['k1'])

# dictname.get(inputKey) -> Value / None
# -----------------------------------------
print(d.get('K1'))
print(d.get('k1'))

# To add new data to an existing dict
# dictname['newKey'] = value
#  <or>
# dictname.setdefault('newKey',value)
d
d.setdefault('K3','V3')
print(d)

for var in d:
  print(var,end=' ') # get list of keys

# <or>
# dictname.keys() -> list of keys
d.keys()

print(d.values())
print(d.items())
#d.pop(inputKey) ->removedValue

# File Handling
open('emp.csv','r')

open('emp.csv')

open('EMP.csv')

# open('E:\\project\\CRM\\customer.txt','r')
#       ------------------------------- // winx
#
# open('/var/log/r1.log','r') //linux
#
#

fobj = open('emp.csv','r')
fobj.read()

fobj = open('emp.csv','r')
fobj.readlines()

fobj = open('emp.csv','r')
s = fobj.read()
fobj.close()

print(s)

fobj = open('emp.csv','r')
L = fobj.readlines()
fobj.close()

print(L)

for var in L:
  print(var.strip())

L[-3:] # last 3 lines

# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
#
# wobj = open('newFile','w')

app = 'flask-CRM'
version = 1.0
port = 5001
debugMode = True
wobj = open('r1.log','w')
wobj.write('Data-1\n')
wobj.write(f'App {app} version is:{version}\n')
wobj.write(f'{app} running port number:{port}\n')
wobj.write(f'{app} mode is {debugMode}\n')
wobj.write('-'*25)
wobj.close()

# 3. Reading data from <file1> ->python ->create/write data to file2
# --------------------------------------------------------------------

fobj = open('InputFile','r')

wobj = open('ResultFile','w')

s = fobj.read() # reading from InputFile
wobj.write(s)   # writing to ResultFile

fobj.close()
wobj.close()

# ContextManager
# -----------------
# with
# as
# ------//python keywords

with open('emp.csv','r') as fobj:
  L = fobj.readlines()
  for var in L:
    print(var.strip())

with open('r2.log','w') as wobj:
  wobj.write('data-1\n')
  wobj.write('data-2\n')
  wobj.write('data-3\n')
  wobj.write('data-4\n')

# findstr/grep command demonstration
# --------------
# 1. open and read input file - line by line
# 2. use membership operator - search a pattern
# 3. display matched pattern lines only - if only style
# -------------------
with open('emp.csv','r') as fobj:
  for var in fobj.readlines():
    if 'sales' in var:
      print(var.strip())

with open('s1.csv','w') as wobj:
  with open('emp.csv','r') as fobj:
    for var in fobj.readlines():
      if 'sales' in var:
        print(var.strip()) # display to monitor
        wobj.write(var) # writing matched contents to file

# Function
# ------------
# Code block - set of statements/code/instruction
# Code reusable
# 1. function definition
#  ----------------------
#  def functionName():
#       ......
# def <-- keyword
# ---
# 2. function call - to invoke a definition
# functionName()

fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('other operation-1')
fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('next operation-2')
print('End of the line')

def f1():
  fobj = open('r1.log','r')
  s = fobj.read()
  fobj.close()
  print(s)

f1()
print('other operation-1')
f1()
print('Next operation-2')
print('End of the line')

fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()

fobj = open('r2.log','r')
s2 = fobj.read()
fobj.close()

fobj = open('emp.csv','r')
s3 = fobj.read()
fobj.close()

def f1(fname):
  fobj = open(fname,'r')
  s = fobj.read()
  fobj.close()
  print(s)

f1('r1.log') # 1st call
print('other operation-1')
f1('r2.log') # 2nd call
f1('emp.csv') # 3rd call
print('Next operation-2')
print('End of the line')

def f1(a1,a2): # Required Arguments
  print("a1=",a1,"a2=",a2)

# f1() TypeError: f1() missing 2 required positional arguments: 'a1' and 'a2'
# f1(100) TypeError: f1() missing 1 required positional argument: 'a2'
# f1(10,20,30) TypeError: f1() takes 2 positional arguments but 3 were given
f1(100,200)
f1('Data1',True)
f1([],[])

def f1(a1=True,a2=100): # default arguments
  print("a1=",a1,"a2=",a2)

f1()
f1(450)
f1(15,25)
#f1(1,2,3) TypeError: f1() takes from 0 to 2 positional arguments but 3 were given

L = []
L.append('data1')
L.append(['D1','D2'])
# L.append() # Error
# L.append("D1","D2") # Error
####
L.pop(1)
L.pop()

# def pop(index = -1):
#

L.pop(1,2) # Error

def f1(a1,a2,a3,a4=True,a5='data'):
  print("OK")

f1(10,20,30)

def f1(a1,a2,a3,a4=True,a5):
  print("OK")

import re
help(re.search)

help(re.sub)

L = ['csh','tcsh','ash','psh','bash']
L.sort()

L

L = ['csh','tcsh','ash','psh','bash']
L.sort(reverse=True) # keyword argument

L

for var in ['D1','D2','D3']:
  print(var)

for var in ['D1','D2','D3']:
  print(var,end=' ')

def f1():
  global app,port
  app = 'fastApi'
  port = 8000

def f2():
  print('From f2 block:')
  print(f'App name {app} port:{port}')

def f3():
  print(f'running port number:{port}')

f1()
f2()
f3()



def fx():
  myApp = 'Flast-CRM'
  return myApp

rv = fx()
print(rv)

myApp # this is not a global variable

def fx():
  v = 10
fx()

fx() == None

def fx():
  return "D1","D2"
fx()

L = []

def f1(a):
  if(a >50):
    return a+100

for var in [51,52,53,10,20,30]:
  r = f1(var)
  L.append(r)

print(L[-3:])
print(L)

# Functional programming
# ---------------------------
# 1. lambda
# 2. list comprehension
# 3. iterator,generator
# 4. map,filter <== functionalCode

L = []
def f1(a):
  return a+100

for var in [10,20,30,40,50]:
  r = f1(var)
  L.append(r)
print(L)
#-------------------------- procedure style
print(list(map(lambda a:a+100,[10,20,30,40,50]))) # functionalStyle

# lambda
# -----------
# 1. lambda - python keyword
# 2. |->unamed function
# 3. function call with args and return value
#    ------------------------------------------
# 4. lambda <list of args>:basicOperation
#
def f1(a1,a2):
  return a1+a2
f1(10,20) # named function call with args

f2 = lambda a1,a2:a1+a2
f2(10,20) # unnamed functioncall with args

def f3(a1):
  return a1 * 0.18

f3(1500)

f4 = lambda a1:a1 *0.18
f4(1500)

f5 = lambda a:a.upper()
f5('welcome')

def F5(a):
  return a.upper()

F5('welcome')

f6 = lambda a1,a2: a1 >a2
f6(150,45)

f6(45,500)

def fx(a):
  if(a >100 and a<200):
    return a+100
  elif(a >500 and a <600):
    return a+500
  else:
    return a+1000

f7 = lambda a1:fx(a1) # like nested function call

f7(150)

import math
def fy(a):
  return math.sin(a)

fy(30)

FY = lambda a:math.sin(a)
FY(30)

def fz(a):
  return a.split(':')
fz('root:x:bin:bash')

FZ=lambda a:a.split(':')
FZ('root:x:bin:bash')

# 2. list comprehension
# --------------------------
# list append operation

L = []
for var in [10,20,30,40,50]:
  r = var + 100
  L.append(r)
L

# [value for iterable]
#          ---(1)---
# ---(2)--
[var+100 for var in [10,20,30,40,50]]

L = []
for var in [10,20,30,40,50]:
  if(var >30):
    r = var + 100
    L.append(r)
  else:
    r = var + 500
    L.append(r)
L

# [True block if condition else False block for iterable]
#                                            ---(1)---
#             -------(2)----------

[var+100 if var >30 else var+500 for var in [10,20,30,40,50]]

# iterator
# ---------//object
#
s = 'hello' # | h | e | l |l |o |
#             |_________________|
iter(s)

s = 'hello'
obj = iter(s)
#
# 1.manual -> next(obj) ->Value... StopIteration
# 2.automatic -> for loop
# 3. typecast to list
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))

s = 'hello'
obj = iter(s)
for var in obj:
  print(var)

fobj = open('emp.csv','r')
for var in fobj:
  print(var.strip())

s = 'hello'
obj = iter(s)
list(obj)

fobj= open('emp.csv','r')
list(fobj)

fobj = open('emp.csv')

d = {}

d['CSV'] = list(fobj)

d

# Generator
#  |->Function - returns an iterator
#              ----------------------// yield

def fA():
  return 10

def fB():
  yield 10

print(type(fA),type(fB))
print('')
print(type(fA()))
print(type(fB()))

fB()

obj = fB()
print(next(obj))

def calc():
  n = 10
  yield n + 100
  yield n + 200
  yield "STDOUT","STDERR"
  yield "D1","D2","D3"

obj = calc()

for var in obj:
  print(var)

obj = calc()
list(obj)

# map(function,collection) ->generator
#     -------- ----------    =========
# filter(function,collection) ->generator
#     ----------------------
print(list(map(lambda a:a+100,[10,20,30,40,50])))

print(list(map(lambda a:a >30,[10,20,30,40,50])))

print(list(filter(lambda a:a >30,[10,20,30,40,50])))

###### end of day 3 #########