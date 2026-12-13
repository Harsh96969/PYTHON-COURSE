# write a python program:
# read a shell name from <STDIN>
# test input shell name is bash - initialize shell profile details
#         |->initialize config filename /etc/bashrc
# test input shell name is ksh - initialize shell profile file /etc/kshrc
# test input shell name is csh - initialize shell profile file /etc/cshrc
# |
# default shell name is /bin/nologin  profile file /etc/profile
#
# display - shell name and profile name
# -----------------------------------------------------------------------

shell_name = input('Enter a shell name:')
if(shell_name == 'bash'):
  fname = '/etc/bashrc'
elif(shell_name == 'ksh'):
  fname = '/etc/kshrc'
elif(shell_name == 'csh'):
  fname = '/etc/cshrc'
else:
  shell_name = '/bin/nologin'
  fname = '/etc/profile'

print(f'Shell name is:{shell_name} and profile filename:{fname}')
