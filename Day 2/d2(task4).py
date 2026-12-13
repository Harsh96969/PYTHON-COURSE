# infra1 = ['Linux','bash','root','16Gb-RAM','i5']
# infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
# infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']

# infra = [ infra1,infra2,infra3] List of List


# increase OL5 server 16Gb-RAM
# add 550GB SSD to OL6 server
# add new DEB15 Linux server details to an existing infra servers
# ex: ['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD']
# -----------------------------------------------------------
# using infra variable

infra1 = ['Linux', 'bash', 'root', '16Gb-RAM', 'i5']
infra2 = ['OL5', 'KSH', 'userA', '8Gb-RAM', 'i3']
infra3 = ['OL6', 'TCSH', 'userB', '8Gb-RAM', 'i7']

infra = [infra1, infra2, infra3]

for server in infra:
    if server[0] == 'OL5':
        server[3] = '16Gb-RAM'

for server in infra:
    if server[0] == 'OL6':
        server.append('550GB-SSD')

new_server = ['DEB15', '/bin/bash', 'admin',
              '16Gb-RAM', 'i7', 'systemD']

infra.append(new_server)

for server in infra:
    print(server)