# file name starts with test
# unittest -> class name starts with test_<...>:
# pytest  ---> function name starts with test..
assert 10 == 10

port = 5000
assert port >3000

assert port < 3000

# pip install pytest
# python -m pytest test_code1.py {enter}
# python -m pytest {enter} <==


import os
os.getcwd()

from os import getcwd
getcwd()

# file: app.py                    file: test_app.py
# ----------------                ---------------------
#                                 import pytest
#                                 from app import get_operation
# def get_operation(url):         def test_demo1():
#       ....                              ... get_operation()
# ---------------------
#
#                                from app import *
#

# Regular expression
# -----------------------
# Search
# Substitute
# Split
# --------// regx operations
# in python -> re module
#
# Search ->  re.search() -> re.search('pattern_str','input_str',re.I) -> <object>/None
#            re.findall() ->re.findall('pattern_str','input_str',re.I)-> List/[]

import re
re.search('sales','101,raj,sales,pune')

re.search('prod','101,raj,sales,pune')

if re.search('sales','101,raj,sales,pune'):
  print('Yes - Given pattern is Matched')
else:
  print('Sorry - Given pattern is not-matched')

if re.search('prod','101,raj,sales,pune'):
  print('Yes - Given pattern is Matched')
else:
  print('Sorry - Given pattern is not-matched')

re.search('SALES','101,raj,sales,pune')

re.search('SALES','101,raj,sales,pune',re.I)

re.search('sales','101,raj,sales,pune,sales,sales,sales')

re.findall('sales','101,raj,sales,pune,sales,sales,sales')

# Regx chars
# ------------
# 1. Basic Regular Expression (BRE) - Single pattern
# --------------------------------------------------------
#   ^  $  ^pattern$  ^$ . .* [] ^[] []$  [^]

# ^  ->  ^pattern
# $  ->   pattern$
#  ^pattern$ --> pattern only
#  ^$ ---> empty line
#  . ---> Any Single Char
#  .* ---> List of ALL

#  [] -> SingleChar

#  [Aa]run --> Arun arun //OK

#  [Aavk][rR]un
#  -------------//4chars
#  Arun ARun vrun vRun krun kRun
#  --------------------------------//OK

# [a-z] - match any lowercase chars
# [A-Z] - match any uppercase chars
# [a-zA-Z] - match any alpha
# [0-9] - match any digits  <or>  \d
# [a-zA-Z0-9] - match any alpha numbers <or> \w

# ^[A-Za-z].*[0-9]$
# -----------------------
# |->starts with any alpha followed by list of anything ends with any digit

# \s - space

# ^\s
# \s$

# ^[a-z] --> line starts with any lowercase chars
#  [^a-z] --> NOT Matching any lowercase chars

# [^a-zA-Z0-9] - NOT Matching any alpha numeric
# --------------
#     |-> match space,specialchars


# 2. Extended Regular Expression (ERE) - Multiple pattern
#   | ()  +  {}

# pattern1|pattern2 ->any order /any one pattern is matched ->True

# (pattern1)(pattern2) ->both pattern should match same order
# (sales)(pune) ->'punesales' ->Notmatch
#                  salespune ->OK

# <pattern>+  -> 1 or more
#  ab+c
#   |  ---> abc abbbbbbbbbbbbbbbbbc //OK

# ^\s+ - line starts with 1 or more space

# {}
# ---
# ab{3}c       ->  abbbc
# ab{3,}c      ->  abbbc abbbbbbbbbbbbbbbbbbbbbbbc //OK     abc abbc //Not-Matched
# ab{3,5}c    -->  abbbc abbbbc abbbbbc //OK

re.search('^sales','101,raj,sales,pune')

re.search('^s','list of sales emps')

re.search('^l','list of sales emps')

re.search('sales$','asfasdfsfasfsfsadfasdfassfasfs sales')

re.search('sales$','asfasdfsfasfsfsadfasdfassfasfs sales,')

'''
>>> files = ['a.html','demo.c','app.py','service.py','ab.c']
>>>
>>> import re
>>> for var in files:
...    if re.search('py$',var):
...       print(var)
...
app.py
service.py
>>> for var in os.listdir('.'):
...    if re.search('pdf$',var):
...       print(var)
...
attention.pdf
Img-Activitypage.pdf
nmcli_examples.pdf
>>>
'''

s = 'langchain is a genai development framework'
re.findall('....$',s)

re.findall('...dev...',s) #   <CHAR><CHAR><CHAR><dev><CHAR><CHAR><CHAR>

re.findall('dev.*',s)

re.search('prod|sales|devops','101,raj,sales,pune')

# re.sub(oldpattern,replace,inputString)
s = '101,raj,sales,pune,1000'
re.sub('sales','prod',s)

re.sub('pune','Hyderabad',s)

re.sub('Bglore','Hyderabad',s)

def connect(args):
  class Connection:
    def __init__(self,args):
      self.args = args
    def method1(self):
      return "Query-1"
    def method2(self):
      return self.args,"STDOUT"
  obj = Connection(args)
  return obj

myobj = connect('connection-dsn')
myobj.method1()

myobj.method2()



import sqlite3
sqlite3.connect('products.db')

conn = sqlite3.connect('products.db')
sth = conn.cursor()
sth.execute("create table product(pid INT,pname TEXT,pcost INT)")

sth.execute("insert into product(pid,pname,pcost) values(101,'pA',1000)")

sth.execute("insert into product(pid,pname,pcost) values(102,'pB',2000)")
sth.execute("insert into product(pid,pname,pcost) values(103,'pC',3000)")
sth.execute("insert into product(pid,pname,pcost) values(104,'pD',4000)")

va = 105
vb = 'pE'
vc = 5000
sth.execute("insert into product(pid,pname,pcost) values(?,?,?)",(va,vb,vc))

sth.execute("select *from product")

sth.fetchone()

sth.execute("select *from product")
sth.fetchall()

sth.execute("select *from product")
sth.fetchmany(3)

sth.execute("select *from product") # generator
for var in sth:
  print(var)

conn.commit()

conn.close()

import sqlite3
myconn = sqlite3.connect('products.db')
sth= myconn.cursor()
sth.execute("select *from product")
for var in sth:
  print(var)


##
json_obj = json.dumps(records,indent=4) # python ->json

emp_records = json.loads(json_obj) # json ->python
myconn.close()

emp_records

# requests
# -> GET operation
import requests
requests.get('https://www.google.com')

'''
>> import requests
>>> r = requests.get('https://www.google.com')
>>> r.status_code
200
>>> if(r.status_code != 200):
...     print('URL download is failed')
...
>>> r.headers
{'Content-Type': 'text/html; charset=ISO-8859-1', 'Date': 'Fri, 11 Dec 2026 09

>>> r.headers['Content-Type']
'text/html; charset=ISO-8859-1'
>>>
>>> web_page = r.text
>>> print(type(web_page),len(web_page))
<class 'str'> 92243
>>>
>>> with open('test.html','w') as wobj:
...     wobj.write(web_page)
...
92243
>>>
'''

import requests

URL = 'https://api.github.com/users/hadley/orgs'
r = requests.get(URL)
r.status_code
r.headers['Content-Type']

py_data = r.json() # web_page = r.text

py_data

'''
#streamlit

import <moduleName>
<moduleName>.member
<or>
from <moduleName> import member
member

###

import Dir1.Dir2.Dir3.modulename
Dir1.Dir2.Dir3.modulename.member


'''

import matplotlib.pyplot
matplotlib.pyplot.plot([1,2,3],[10,5,15])

import matplotlib.pyplot as plt
plt


####  End of DAY5 ######