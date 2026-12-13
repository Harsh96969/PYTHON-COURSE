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
