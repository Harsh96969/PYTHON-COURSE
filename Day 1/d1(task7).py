# read a n value from <STDIN>
# test - input n value is numerical string ->type cast to int
#                                          -> do simple arithmetic
#                                          -> display result
#                          |->NOT numerical string
#                                  |->input string is not number Type
#
# isdigit()
# ----------//method

n = input('Enter n value:')
if n.isdigit():
  n = int(n) + 10
  print(f'Updated n value:{n}')
else:
  print(f'Sorry given n value :{n} is not a digit')
