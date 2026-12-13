# Write a python program use while loop
#  - initialize a pin Number (ex: pin = 1234)
#  - read a pin Number from <STDIN>
#  - test with input pin and existing pin ->Break ->Success
#
#  - if a 3 attempts are failed - pin is blocked

pin = 1234
count = 0
max = 3
while(count < max):
  p = input('Enter a pin Number:')
  count = count + 1
  if int(p) == pin:
    print(f'Success pin is matched - {count}')
    break # exit from loop

if(int(p) != pin):
  print('pin is blocked')
