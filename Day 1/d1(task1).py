# Write a python program:
# read a productName,productID,Cost and dispatch status from <STDIN>
# use print() - display product details to monitor.
# Note: keep interactive input

pname = input('Enter a Product Name:')
pid = input(f'Enter {pname} ID:')
brand = input(f'Enter {pname} Brand:')
pcost = input(f'Enter {pname} Cost:')
pstatus = input('Enter dispatch status:')

print(f'''Product name is:{pname}
----------------------------------
{pname} ID is:{pid}
---------------------
{pname} Brand is:{brand}
---------------------------
{pname} Cost is:{pcost}
---------------------------
Dispatch status:{pstatus}
---------------------------------''')