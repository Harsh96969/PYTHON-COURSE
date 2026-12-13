# Task-1
# ----------
# 1. Create an empty dict
# 2. read a networks.cfg file - read line by line
#     split each line into multiple values based on =
#     initialize splitted values to dict(Key:value)
# 3. display - dict key:value
# 4. update:
#       onboot=true
#       botoproto=static
#    add:
#      IPADDR=10.20.30.40
#      PREFIX=24
#      DOMAIN=example.com
#      DNS1=122.344.55.55
#      DNS2=333.444.23.44
# 5. display - updated dict
# 6. create a new network config file(ex: new_networks.cfg)
# 7. write updated dict data -> new_networks.cfg file
#                                (INI format) onboot=true
#-------------------------------------------------------------------------

import pprint

networks = {} # empty dict

with open('C:\\Users\\amrit\\OneDrive\\Desktop\\training\\day 3\\networks.cfg','r') as fobj: # open a network.cfg file
  for var in fobj.readlines(): # read line by line
    var = var.strip() # remove \n
    K,V = var.split('=') # split each line into multiple values
    networks[K] = V # add splitted data to dict

pprint.pprint(networks) # display network

# update
networks['onboot'] = 'true'
networks['bootproto'] = 'static'
# add
networks['IPADDR'] = '10.20.30.40'
networks['PREFIX'] = 24
networks['DOMAIN'] = 'example.com'
networks['DNS1'] = '122.344.55.55'
networks['DNS2'] = '333.444.23.44'

# updated dict
print('') # empty line
pprint.pprint(networks) # display network params

# Create new network config file and write dict data to configFile
with open('new_networks.cfg','w') as wobj:
  for var in networks:
    wobj.write(f'{var}={networks[var]}\n') # writing updated dict to configFile

def f1():
  networks = {}
  return networks

def f2(networks):
  with open('C:\\Users\\amrit\\OneDrive\\Desktop\\training\\day 3\\networks.cfg','r') as fobj:
    for var in fobj.readlines():
      var = var.strip()
      K,V = var.split('=')
      networks[K] = V
  return networks

def f3(networks):
  for var in networks:
    print(f'{var} - {networks[var]}') # display key-value

def f4(networks):
  networks['onboot'] = 'true'
  networks['bootproto'] = 'static'
  networks['IPADDR'] = '10.20.30.40'
  networks['PREFIX'] = 24
  networks['DOMAIN'] = 'example.com'
  networks['DNS1'] = '122.344.55.55'
  networks['DNS2'] = '333.444.23.44'
  return networks

def f5(networks):
  with open('C:\\Users\\amrit\\OneDrive\\Desktop\\training\\day 3\\new_networks.cfg','w') as wobj:
    for var in networks:
      wobj.write(f'{var}={networks[var]}\n') # writing updated dict to configFile


empty_networks = f1()
file_networks = f2(empty_networks)
f3(file_networks)
updated_networks = f4(file_networks)
print('\n Updated dict details:-')
f3(updated_networks) # calling again with different params
f5(updated_networks)
