instances = [
    {
        'OS_name': 'Linux',
        'vm.cfg': 'vm1.cfg',
        'IPAddress': '192.168.1.10',
        'portNumber': 22
    },
    {
        'OS_name': 'OL8',
        'vm.cfg': 'vm2.cfg',
        'IPAddress': '192.168.1.11',
        'portNumber': 22
    },
    {
        'OS_name': 'Ubuntu',
        'vm.cfg': 'vm3.cfg',
        'IPAddress': '192.168.1.12',
        'portNumber': 22
    }
]

print(instances[0])
print(instances[0]['OS_name'])
print(instances[1]['IPAddress'])

instances[1]['IPAddress'] = '192.168.1.20'

instances.append({
    'OS_name': 'Debian',
    'vm.cfg': 'vm4.cfg',
    'IPAddress': '192.168.1.13',
    'portNumber': 22
})

instances = {
    'OS_name': ['Linux', 'OL8', 'Ubuntu'],
    'vm.cfg': ['vm1.cfg', 'vm2.cfg', 'vm3.cfg'],
    'IPAddress': [
        '192.168.1.10',
        '192.168.1.11',
        '192.168.1.12'
    ],
    'portNumber': [22, 22, 22]
}

print(instances['OS_name'])
print(instances['OS_name'][0])
print(instances['IPAddress'][1])

instances['IPAddress'][1] = '192.168.1.20'

instances['OS_name'].append('Debian')
instances['vm.cfg'].append('vm4.cfg')
instances['IPAddress'].append('192.168.1.13')
instances['portNumber'].append(22)