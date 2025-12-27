from netmiko import ConnectHandler

def acces_netmiko():
    router = {
        'device_type': 'cisco_iosxr',
        'host': 'sandbox-iosxr-1.cisco.com',
        'username': 'admin',
        'password': 'C1sco12345',
        'port': 22,
    }

    connection = ConnectHandler(**router)

    clock = connection.send_command("show clock")
    print(clock)

    interfaces = connection.send_command("show ip interface brief")
    with open("interfaces.txt", "w") as f:
        f.write(interfaces)

    connection.disconnect()

def dire_bonjour():
    print("Hello, Git!")

dire_bonjour()
