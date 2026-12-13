records = ('101,raj,sales,pune,1000','102,tom,HR,bglore,2000',
           '103,leo,prod,mumbai,3000','104,shan,sales,hyd,4000',
           '105,bibu,prod,chennai,5000')
#  Given tuple
#  |->Iterate a given tuple
#  |->Display Emp name in Title case
#  |->Display Emp working City in Uppercase
#  |->Calculate Sum of emp's cost and display total cost at the end
#
total = 0
for var in records:
  eid,ename,edept,ecity,ecost = var.split(',')
  print(f'Emp name is:{ename.title()}\t City:{ecity.upper()}')
  total = total + int(ecost)
else:
  print('-' * 45)
  print(f"\t Sum of Emp's Cost is:{total}")
  print('-' * 45)
