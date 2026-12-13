L = []

def f1(a):
  return a+100

for var in [10,20,30,40,50]:
  r = f1(var)
  L.append(r)

print(L)

list(map(lambda a:a+100,[10,20,30,40,50]))

print(0)
print(1)
print(-1)
print(12312333333333333333)
print(0.0)
print(-1.3)

# To determine the type
# type(value)
print(type(0))
print(type(0.0))

print(4500)
print('4500Rs') # "" ''
print("4590.32$")

# product - device
#              |->ID,name,Cost,status
print('Device name laptop')
print('Device ID: S1324234')
print('Device Cost is:59999.42')
print('Device Working Status:True')

# Variable - namespace / placeholder - holding a value

pname = "laptop"
PID = 'S42421'
pcost = 49999.54
pstatus = True

print(pname)
print('product name is:',pname) # 1st style
print('product name is:%s'%(pname)) # 2nd style
print('product name is:{}'.format(pname)) # 3rd style
print(f'product name is:{pname}') # 4th style

pname = 'switch'
pID = 456
pCost = 50000.34
pstatus = True

print(f'Product name is:{pname}')
print(f'{pname} ID is:{pID}')
print(f'{pname} Cost is:{pCost}')
print(f'Dispatch status:{pstatus}')
print('---------------------------------')

# Multiline string
print('''data1
data2
data3''')

pname = 'Laptop'
pID = 456
pCost = 50000.34
pstatus = True

print(f'''Product name is:{pname}
----------------------------------
{pname} ID is:{pID}
---------------------
{pname} Cost is:{pCost}
---------------------------
Dispatch status:{pstatus}
---------------------------------''')

# Typecast
n = 45
print(type(n))

# Convert to float -> float()
float(n)

# convert to str
str(n)

f = 145.3256
int(f)

str(f)

print(type(True),type(False))

print(bool(0),bool(0.0),bool(''))

print(bool(-1))


n = input('Enter n value:')
print(n,type(n))

n


# Arithmetic Operators
#  + - * / // % **
print(10+20)
print(10+20.0)
n = 1
n = n + 1
print(n)

n = 1
n+=1 # n = n + 1
print(n)

# string
#  + *
print('Hello'+'Python')

print('Python'+str(3.15)+'Version')

s1 = '40'
s2 = '60'
print(s1+s2) #### (A) 4060
print(int(s1)+int(s2)) ### (B) 100
print(s1+"Rs") ### (C) 40Rs
print(type(int(s1)+float(s2))) ## (D) <class 'float'>

# Relational Operators
#  == != < <= > >=
98.45 > 90

'root' == 'root'

'root' == 'Root'

# LogicalOperators
#  and or not

port = 5000
port >3000 

port < 6000 

port >3000 and port <6000 

port = 8000
port >3000 and port <6000

server_name = "Linux"
server_name == "Linux" or server_name == "winx"

True

not True

not False

# membership operators
# in, not in
s = '101,raj,sales,pune,1000'

'sales' in s

'prod' in s

# Any Expression/function/method ->bool
# use conditional statement - if statement
# if only - 1
'''
if(condition):
  True block

# if-else
if(condition):
  True block
else:
  False block

# if-elif..elif ..elif.. else
if(condition1):
  True block1
elif(condition2):
  True block2
elif(condition3):
  True block3
..
elif(conditionN):
  True blockN
else:
  False
'''

if(True):
  print('This is Trueblock-1')
  print('This is Trueblock-2')
  print('This is Trueblock-3')

print('Next Section')

if(input('')):
  print('Yes')
else:
  print('No')

input('')

bool('')

input('')

bool('kk')

if(None):
  print('Yes')
else:
  print('No')

n = input('Enter n value:')
if(n):
  print(f'n value is:{n}')
else:
  print(f'Sorry your input is missing')

n = input('Enter n value:')
if(n):
  print(f'n value is:{n}')
else:
  print(f'Sorry your input is missing')


# Looping statements
#Conditional style loop - while
i = 0
while i < 5:
  print(f'i value:{i}')
  i = i+1

while False:
  print('Hello')

# 2. Collection style loop  - for
for var in 'python':
  print('var value:',var)
  print('------------------')

for var in 'Ab':
  print('var value:',var)
  print('------------------')

for var in 'abcdef':
  if(var == 'c'):
    break
  else:
    print(var)

for var in 'abcdef':
  if(var == 'c'):
    continue
  else:
    print(var)

# Python - String
# -------------------
# str '' <or> ""
# Collection of chars
# immutable
s='python' 
print(s[0])
print(s[3])
print(s[5])
print(s[6])

s='python'
print(s[1:4])

print(s[1:]) # from 1st index to till end of the index

print(s[:1]) # from 0th index

s='python'
s[-1]

len(s)

s[-2]

s[-2:]

s[-3:]

# string methods
# ------------------
# function Vs method
# --------    --------
# |               |__ object.functionCall - OOPs
# directCall - Procedure style
# String methods are built-in functions used to work with text strings.

s = 'python'
s.upper() # methodCall - convert to uppercases

"ABC".lower()

"ABC".title()

"ABC".isupper()  # obj.isXYZ() ->bool

# help(str)
s1 = '45'
s2 = 'abc'
print(type(s1),type(s2))
print(int(s1) + 100)
int(s2)

s1.isdigit()

s2.isdigit()

help(str.isdigit)

s = 'data'
s.strip()
# type(s) -> determine the type -> <class 'str'>
# help(str.strip) <or> help(s.strip)

help(str.strip)

s = 'data\n'
s.strip()

s = 'data\t'
s.strip()

s = 'data '
s.strip()

s = 'data:'
s.strip()

s.strip(':')

model = input('Enter a llm model name:')
if(len(model) == 0):
  print('Sorry your not entered anything')
else:
  print(f'Input model name is:{model}')

model = input('Enter a llm model name:')
if(len(model) == 0):
  print('Sorry your not entered anything')
else:
  print(f'Input model name is:{model}')

# help(str.count)
model.count("gemma2b")

model.count("xyz")

model = input('Enter a llm model name:')
if(len(model) == 0):
  print('Sorry your not entered anything')
else:
  print(f'Input model name is:{model}')

# Vs

if(model):
  print(f'Input model name is:{model}')
else:
  print('Sorry your not entered anything')

model = input('Enter a llm model name:')
if(len(model) == 0):
  print('Sorry your not entered anything')
else:
  print(f'Input model name is:{model}')

# Vs

if(model):
  print(f'Input model name is:{model}')
else:
  print('Sorry your not entered anything')


s = 'python'
s.upper()

s

s = 'data\n'
s.strip()

s

s = 'data\n'
s = s.strip()
print(s)

s

input()

print()

rv = print()
rv == None

print(type(None))

if(print('Hello')):
  print("Yes")
else:
  print("No")

# bytes - python 3.x

v = b'Abc'
print(type(v))
print(v[0])
print(v[-1])

for var in v:
  print(var)

v.decode() # convert to str

msg="This is test message device-A"
print(type(msg),len(msg))

msg.encode()

transmit = msg.encode()
print(transmit)

final_msg = transmit.decode()
print(final_msg)

########### End of DAY1 #########