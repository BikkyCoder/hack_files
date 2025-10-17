import subprocess
import re

def get_wifi_passwords():
    # Get all saved WiFi profiles
    output = subprocess.check_output('netsh wlan show profiles', shell=True).decode()
    profiles = [line.split(':')[1].strip() for line in output.split('\n') if 'All User Profile' in line]

    # Iterate through each profile and retrieve its password
    for profile in profiles:
        try:
            # Get the password for the current profile
            output = subprocess.check_output(f'netsh wlan show profile name="{profile}" key=clear', shell=True).decode()
            password = [line.split(':')[1].strip() for line in output.split('\n') if 'Key Content' in line]
            if password:
                print(f"Profile: {profile}, Password: {password[0]} - main.py:16")
            else:
                print(f"Profile: {profile}, Password: Not Found - main.py:18")
        except Exception as e:
            print(f"Error retrieving password for profile {profile}: {str(e)} - main.py:20")

    # Get all nearby WiFi networks
    output = subprocess.check_output('netsh wlan show networks mode=bssid', shell=True).decode()
    networks = re.findall(r'SSID\s*:\s*(.*?)\s*BSSID\s*:\s*(.*?)\s*Signal\s*:\s*(.*?)\s*Channel\s*:\s*(.*?)\s*Authentication\s*:\s*(.*?)\s*Encryption\s*:\s*(.*?)\s*', output)

    # Print the details of each network
    for network in networks:
        print(f"Network Name: {network[0]} - main.py:28")
        print(f"BSSID: {network[1]} - main.py:29")
        print(f"Signal: {network[2]} - main.py:30")
        print(f"Channel: {network[3]} - main.py:31")
        print(f"Authentication: {network[4]} - main.py:32")
        print(f"Encryption: {network[5]} - main.py:33")
        print("")

    # Get all saved WiFi connections
    output = subprocess.check_output('netsh wlan show interfaces', shell=True).decode()
    connections = [line.split(':')[1].strip() for line in output.split('\n') if 'Connection' in line]

    # Iterate through each connection and retrieve its password
    for connection in connections:
        try:
            # Get the password for the current connection
            output = subprocess.check_output(f'netsh wlan show interface name="{connection}" key=clear', shell=True).decode()
            password = [line.split(':')[1].strip() for line in output.split('\n') if 'Key Content' in line]
            if password:
                print(f"Connection: {connection}, Password: {password[0]} - main.py:47")
            else:
                print(f"Connection: {connection}, Password: Not Found - main.py:49")
        except Exception as e:
            print(f"Error retrieving password for connection {connection}: {str(e)} - main.py:51")

# Call the function to retrieve all WiFi passwords
get_wifi_passwords()







# import subprocess

# def get_wifi_passwords():
#     # Get all saved WiFi profiles
#     output = subprocess.check_output('netsh wlan show profiles', shell=True).decode()
#     profiles = [line.split(':')[1].strip() for line in output.split('\n') if 'All User Profile' in line]

#     # Iterate through each profile and retrieve its password
#     for profile in profiles:
#         try:
#             # Get the password for the current profile
#             output = subprocess.check_output(f'netsh wlan show profile name="{profile}" key=clear', shell=True).decode()
#             password = [line.split(':')[1].strip() for line in output.split('\n') if 'Key Content' in line][0]
#             print(f"Profile: {profile}, Password: {password} - main.py:14")
#         except Exception as e:
#             print(f"Error retrieving password for profile {profile}: {str(e)} - main.py:16")

# # Call the function to retrieve all WiFi passwords
# get_wifi_passwords()