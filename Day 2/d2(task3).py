#config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
# delete 1st index
# append new config C:\\win32\\f1.cfg
# modify 0th index /etc/hosts
config_files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')

tv = list(config_files)

del tv[1]

tv.append(r'C:\win32\f1.cfg')

tv[0] = '/etc/hosts'

config_files = tuple(tv)

print (f'Updated config files are:{config_files}')