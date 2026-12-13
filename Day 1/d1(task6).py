# Given string S = '123456789'
# Calculate sum of the S values (or) sum of digits

S = '123456789'
t = 0
for var in S:
  t = t + int(var)
else:
  print(f'Sum of {S} is {t}')
