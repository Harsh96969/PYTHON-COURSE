# Task
# Write a python program:
# Create an empty list and display no.of items using len() ->0
# use - while loop - limit is 5
#        - read a deviceName from <STDIN>
#        - append/add input deviceName to an existing list
# display no.of items ->5
# using for loop - display list of devices one by one.
# -----------------------------------------------------------------

# using while
devices = [] # empty list
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  devices.append(dname) # add input data to an existing list
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)

devices = [] # empty list
print(f'No.of devices:{len(devices)}')


#using for
# devices = []

# print("Number of devices:", len(devices))

# for i in range(5):
#     device_name = input("Enter device name: ")
#     devices.append(device_name)

# print("Number of devices:", len(devices))
# print("Devices:")
# for device in devices:
#     print(device)
