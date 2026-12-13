devices = [{'id':'R1','name':'routerA','config':'/etc/f1'},
           {'id':'R2','name':'routerB','config':'/etc/f2'},
           {'id':'R3','name':'routerC','config':'/etc/f3'}]

# Q1. determine the devices type
# Q2. display /etc/f2 file
# Q3. modify  /etc/f3 -> /etc/lib/f3.cfg
# Q4. add new key called device_status - initialize bool value
#

#Q1
print(type(devices))

print(type(devices[0]))
#q2
for device in devices:
    if device['id'] == 'R2':
        print(device['config'])
#q3
for device in devices:
    if device['id'] == 'R3':
        device['config'] = '/etc/lib/f3.cfg'

#q4
for device in devices:
    device['device_status'] = True
    print(device)