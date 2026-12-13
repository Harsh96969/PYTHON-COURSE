pname = 'Laptop'
pcost = 59999.45
pid = 123
pstatus = True

# List - Collection of different types of value
# ListName = [list of items]

prod_info = ['Laptop',59999.45,123,True]
print(type(prod_info))
print(len(prod_info))

# To fetch/get single item from given list
# listName[index] ->Value
# --------   |--->IndexError if index is outof range
#   |->NameError if variable is not defined
prod_info[0]

prod_info[-1]

prod_info[-2:] # last two items

for var in prod_info:
  print(var)

for var in 'hello':
  print('TestMessage',var)

print('') # empty line

for var in ['hello']:
  print('DevMessage:',var)

'e' in 'hello'

'index.html' in ['p1.c','p2.java','demo1.py','index.html','r1.log']

#python string(str) is immutable - we can't modify/delete nth Item
s='abcd'
s[1] = 'x' # Error

del(s[1])

# list is mutable
# To modify an existing item
# listName[OldIndex] = UpdatedValue
L=['D1','D2',140,44.32,True,'D3']
L[1] = 'Demo1' # modification
L

del(L[1])

L

# listName.pop(index) -> removedValue
# listName.pop() -> removeLastIndexValue

v = 'i likes python'
v.replace('python','java')

v

v = v.replace('python','java')

s='hello'
del(s) # OK  Vs del(s[1]) ->Error

L=['Unix','Winx']
print(len(L)) # 2

# How to Add new item to an existing list?
#  1. ListName.append(value) ->None
#  2. ListName.insert(index,value) ->None
L.append('DEB15')
L.append('OL5')
L

L.insert(1,'Qnx')

L

# List - Collection of different types of value - index - mutable - []
# Tuple - Collection of different types of value - index - immutable - ()

print(type([]),type(()))

device_info = ('STM32','12V',4590.32,True)
print(type(device_info),len(device_info))

print(device_info[0])
print(device_info[-1])
print(device_info[-2:])

for var in device_info:
  print(var)

v1 = ()
print(type(v1))

v2 = (10) # same as v2 = 10
print(type(v2))

v3 = (10,)
print(type(v3))

v4 = 10,20
print(type(v4))

# Multiple initialization

v1,v2,v3 = 100,'demo1','4KB'
#
print("v1=",v1)
print("v2=",v2)
print("v3=",v3)

emp_info = ['Raj','sales','pune',1000]
ename,edept,eplace,ecost = emp_info

print(ename)
print(edept)
print(eplace)
print(ecost)

# split() - split single data ->multiple values//list

s = '101,raj,sales,pune,1000'
print(type(s),len(s))

s.split(',')

L = s.split(',')

eid,ename,edept,eplace,ecost = s.split(",")

print(f'Emp name is:{ename} working dept is:{edept}')
tax = int(ecost) * 0.18
gs = tax + int(ecost)
print(tax)
print(gs)

L=['Demo1','root','8th Dec 2026']
# "".join(inputList) ->str

",".join(L)



# List of List  -> [[],[],[],...[]]
# List of Tuple -> [(),(),(),(),...()]

# Tuple of List  ---> ([],[],[])
# Tuple of Tuple  -----------------> ((),(),())
# ----------------// MD
# list []
# tuple ()

infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']
## Vs
infra = [ infra1,infra2,infra3] # List of List
infra

print(infra[0])
print(infra[0][0])
print(infra[0][1])
print(infra[0][2])
print(infra[0][-1])

infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']

infra = [ infra1,infra2,infra3] # List of List
infra

# increase OL5 server 16Gb-RAM
# add 550GB SSD to OL6 server
# add new DEB15 Linux server details to an existing infra servers
# ex: ['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD']
# -----------------------------------------------------------
# using infra variable

infra[1][3] = '16Gb-RAM' # infra[1][-2] = '16Gb-RAM'
infra[2].append('550GB SSD')
infra.append(['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'])

infra

len(infra)

# List of tuple
#------------------
# [(),(),()]

infra1 = ('Linux','bash','root','16Gb-RAM','i5')
infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

infra = [infra1,infra2,infra3]
infra

infra.append(('DEB15', '/bin/bash', 'admin', '16Gb-RAM', 'i7', 'systemD'))

infra

T = ([],[])    # tuple of list
print("A:",len(T)) # 2
T[0].append('D1')
T[0].append('D2')
T[0].append('D3')
T[0].append('D4')
T[0].append('D5')
print("B:",len(T)) # 2

T

T[0][1] = 'Demo2' # OK
T

T[0] = 'Demo2' # Error

# Tuple of Tuple

infra1 = ('Linux','bash','root','16Gb-RAM','i5')
infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

infra = (infra1,infra2,infra3)
infra

infra[1][2]

# dict - Collection of items - key:value // data
# ----
#  |-> NOT index based
#  |-> mutable
#  |-> dict key must be unique ; value can duplicate
#  |-> {}
#  |-> dictName = {'Key1':Value,'Key2':Value,'Key3':Value}
#                   -----------|------------|------------
#   +-----------------+
#   |  Key   |  Value |
#   +-----------------+
#   |        |        |
#   +--------|--------+
#   |        |        |
#   +-----------------+
#   |        |        |
#   +-----------------+

# os env - dict
# system property data - dict
# webscrabing,online form - dict
# JSON object - dict
# metadata - dict

emp = {'eid':123,'ename':'Raj','edept':'sales'}
print(type(emp))
print(len(emp))

print(emp['eid'])

print(emp['Eid'])

for var in emp:
  print(var) # list of keys

# emp['eid']
# dictName['Key'] ->Value
for key in emp:
  print(emp[key]) # value

for key in emp:
  print(f'{key} - {emp[key]}')

# in html
# Enter a login: <input type="text" name="n1"> ...
# |              _____________
# Enter a login :|____leo_______|
#         ..
#  (Sumit)
#    |---------------------------> {'n1':'leo'}
#                                  ==============

# How to modifi an existing dict data
# dictName[oldKey] = UpdateValue
#
d={'K1':100,'K2':1.44,'K3':'demoA','K4':True}
d

d['K2'] = "/etc/networks" # modification
d

# dictName[oldKey] = UpdateValue  - modification
# Vs
# dictName[newKey] = Value        - adding new data

d

d['K2'] = '/var/log/r1.log' # modification
d['K5'] = '10.20.30.40'     # adding new data
d

# To delete nth record from dict
# dictname.pop(inputKey) ->removedValue
#
d.pop('K3')

d

# 'inputKey' in dictName ->bool
'K1' in d

'K3' in d

devices = {} # empty dict
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  K = input('Enter a device ID:')
  if K in devices:
    print(f'Sorry the device {K} is already exists')
    continue
  else:
    dname = input('Enter a device name:')
    devices[K] = dname # adding new data to an existing dict

  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for key in devices:
  print(f'{key} - {devices[key]}')

e1 = {'eid':[101,102,103],
      'ename':['Mr.A','Mr.B','Mr.C'],
      'edept':('sales','prod','devops'),
      'eplace':{'p1':'pune','p2':'bglore','p3':'hyderabad'}}
print(type(e1))

e1

print(e1['eid'][0])
print(e1['ename'][0])
print(e1['edept'][0])
print(e1['eplace']['p3'])
#--------- =========
#    [key][nestedValue]
#




# [Instance-Host]
#  - OS name
#  - vm.cfg
#  - IPAddress
#  - portNumber

# list of dict
hosts = [{'os':'RHL5','config':'vm.cfg','IP':'10.20.30.40','port':9091},
         {'os':'RHL6','config':'vm.cfg','IP':'10.20.30.50','port':9092},
         {'os':'RHL9','config':'vm.cfg','IP':'10.20.30.60','port':9093}]
hosts

hosts.append({'os':'OL8','config':'vm.cfg','IP':'10.20.33.33','port':5051})
hosts

## dict of list
hosts = {'os':['RHL5','RHL6','RHL9'],
         'config':['vm.cfg','vm.cfg','vm.cfg'],
         'IP':['10.20.30.40','10.20.33.44'],
         'port':[9091,9092,9093,5051]}
hosts

hosts = {}
hosts['VM1']={'os': 'RHL5', 'config': 'vm.cfg', 'IP': '10.20.30.40', 'port': 9091}
hosts['VM2']={'os': 'RHL6', 'config': 'vm.cfg', 'IP': '10.20.30.50', 'port': 9092}
hosts['VM3']={'os': 'RHL9', 'config': 'vm.cfg', 'IP': '10.20.30.60', 'port': 9093}
hosts

import pprint
pprint.pprint(hosts)

d={}
d['K1']=[{'K1':['url1','url2','url3','url4'],'K2':{'K1':['D1','D2']}}]
d['K2']=100
d['K3']={'K1':{'K1':{'K1':['bash','ksh']}}}
print(d)

import pprint
pprint.pprint(d)

pprint.pprint(d['K1'])

list
tuple
dict
#-----------

# Java Script Object Notation - JSON
# -----------------------------------
# Client --------request--->--------- Server --->----- serverscripts
#                                                       |
#  ---------------------<-------------------------------|
#            response  1. Webpage <html>+{{data}}..</html>
#            response  2. Data Only - JSON
#
# python  ------------------- json
# int,float                   int,float
#  str                        str
# True False                   true false
# None                          nil
# list  <----------------------> array
# tuple ------------------------> array (mutable)
# dict <-------------------------> object {'key':Value}

import json

# from json to python
# json.loads(input_json) ->convert_to python

# from python -> json
# json.dumps(input_python) ->output_to json

d={'K1':('D1','D2','D3'),'K2':[10,20,30],'K3':{'K1':'V1','K2':'V2'}}
print(type(d))

js = json.dumps(d) # convert to json

js

json.loads(js) # convert from json to python

json.dumps(d,indent=2) # convert to json

print(json.dumps(d,indent=2) )

import requests
requests.get('https://api.github.com/users/hadley/orgs')

r = requests.get('https://api.github.com/users/hadley/orgs')
r.headers
r.headers['Content-Type']

pd_data = r.json() # download it ->convert to python

print(type(pd_data))

len(pd_data)

print(type(pd_data[0]))

pd_data[0]['login'] # list of dict

# set  - Collection of unordered items
# ----
#   |-> is not index based
#   |-> is not key:value pair
#   |-> not allows duplicate item

print(type({}))

s = {'K1','K2',10,20,10,10,10,20,10,10,'K1','V1','K2'}
print(type(s),len(s))
print(s)

L = ['data1','data2','data2','data2','data3','data3']
print(len(L))

set(L) # typecast to set

list(set(L))

s={'D1','D2'}
s.add('D3') # setname.add(Single)
s.update(['D4','D5','D3']) # setname.update(collection)
s

s={'D1',10,20,30,40,50}
s.remove(10) # 1
s.discard(30) # 2
s.pop()

s

log1 = ['systemd','init','apache2','httpd']
log2 = ['init','apache2','prometheus','winutils']

set(log1) # typecast to set
set(log2) # typecast to set

# union            |    <or>  union()
# intersection     &     <or> intersection()
# difference       -     <or>  difference()
# symmetric_difference   ^  <or> symmetric_difference()

S1 = set(log1) # typecast to set
S2 = set(log2) # typecast to set

S1|S2 # union

S2|S1

print(S1.union(S2))
# <or>
print(S2.union(S1))

print(S1.intersection(S2))
# <or>
print(S2.intersection(S1))

print(S1.symmetric_difference(S2))
# <or>
print(S2.symmetric_difference(S1))

print(S1.difference(S2))
# <or>
print(S1-S2)

print(S2.difference(S1))
# <or>
print(S2-S1)

## module
#  ----------
#  |->existing python code/file
#  |->Code resuable
# ex: json requests pprint ...

'''
E:\> dir {Enter}
<empty> - There is no file
E:\> notepad ab.py # create a new python

file: E:\ab.py
-------------------
app = 'flask'
port = 5000
-------------------
E:\> dir {Enter}
ab.py
E:\> python ab.py {Enter}
<empty>

E:\>python {Enter}
>>>
>>> import ab   # sourcing / including/loading
>>> ab.app      # <moduleName>.<member>
flask
>>> exit()
E:\>notepad p1.py
import ab
print(ab.app)
------------------
E:\>python p1.py
flask
E:\> dir
ab.py <== loadable file
p1.py <== running file

ab.py
p1.py
----------//same directory
E:\>mkdir Demo
E:\>cd Demo
E:\Demo\>notepad p2.py
import ab
print(ab.app)

E:\Demo\> python p2.py
ModuleNotFound 'ab' module
..............

import module
|-> 1st test - where module is located ? refer sys.path ->list
E:\>                                           ---------
     |->2nd -> if module is exists
                                |-> pvm ab.py -> ab.pyc
                                     |-> ab.pyc
                                     __pycache__/ab.pyc

pip install <moduleName>
mac/linux -> pip3 install <moduleName>

'''

import os
import sys
sys.platform

os.system("uname -a")

obj = os.popen("uname -a")
obj.read()

######### End of day2 #########