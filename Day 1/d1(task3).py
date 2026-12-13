# Write a python program:
# read a login name from <STDIN>
# test - input login user is root <or> admin
#        -----------------------------------
#         |-> read a port Number and initialize app details
#             // previous code
#   -  display message your not admin if login user name is not matched

login_name = input('Enter a login name:')
if(login_name == 'root' or login_name == 'admin'):
  port = input('Enter a port number:')
  if int(port) > 5000 and int(port) < 6000:
    app = "CRM"
  else:
    app = "demoApp"
  print(f'App name is:{app} running port number:{port}')
else:
  print('access denied: your not admin')