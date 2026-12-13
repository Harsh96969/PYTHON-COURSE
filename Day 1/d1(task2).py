# Write a python program:
# -> read a port number from <STDIN>
# -> Test input port number range is 5001-5999
#               -> initialize app name is CRM
#    |__ initialize app name is demoApp
# -> display app name and running port number to monitor.
# ----------------------------------------------------
port = input('Enter a port number:')
if int(port) > 5000 and int(port) < 6000:
  app = "CRM"
else:
  app = "demoApp"
print(f'App name is:{app} running port number:{port}')
