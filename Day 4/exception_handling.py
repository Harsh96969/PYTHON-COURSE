print("Test-1")
print("Test-2")
print("Test-3")
var = 120
try:
    print(var)
except Exception as eobj:
    print(eobj)
else:
    print(var+100)
finally:
    print(f'Var value is:{var}')
print("Test-4")
print("Test-5")
try:
    fobj = open('invalidFile','r')
except Exception as eobj:
    print(eobj)
else:
    for var in fobj: # generator
        print(var)

print("End of the line")

try:
  login_name = input('Enter a login name:')
  if(login_name != 'root'):
    raise ValueError('Sorry your not a root user')
except Exception as eobj:
  print(eobj)
else:
  print('Login is Success')

try:
  login_name = input('Enter a login name:')
  if(login_name != 'root'):
    raise ValueError('Sorry your not a root user')
except Exception as eobj:
  print(eobj)
else:
  print('Login is Success')

import logging
# help(logging.basicConfig)
logging.basicConfig(filename='app.log',level=logging.INFO)
logging.info('Operation is done')

logging.info('Demo1')

import logging

logging.basicConfig(
    filename='pin_history.log',
    filemode='a',
    level=logging.INFO,
    format='%(levelname)s %(asctime)s %(message)s',
)

pin = 1234
count = 0
while(count < 3):
    count = count + 1
    p = input('Enter a pin Number:')
    if(int(p) == pin):
        logging.info(f'Success pin is matched - {count}')
        print(f'Success - pin is matched - {count}')
        break
    else:
        logging.warning(f'Failed - User input pin {p} is not matched')

if(int(p) != pin):
    print('Sorry your pin is blocked')
    logging.error('Sorry your pin is blocked')

###### End of the day4 ########