#From this code you can get the saved Wi-Fi passwords by just running that program.

import subprocess

#Get metadata of your wifi

data = subprocess.check_output(['netsh', 'wlan', 'show',

'profiles']).decode('utf-8', errors="backslashreplace").split( '\n')

#Extract available Wi-Fi profiles names

profile = []

for i in data:

    if "All User Profile" in i:

        profile.append(i.split(":") [1] [1:-1])

for i in profile:

    try: # Extract Hetadata of each profile

        results = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles', i, "key=clear"]).decode('utf-8',

errors="backslashreplace").split(

                '\n')

        result = []

#Extract passwords from that metadata

        for b in results:

            if "Key Content" in b:

                result.append(b.split(":") [1] [1:-1])

#Print The Passwords in beautify way

        try:

            print("{:<30}| {:<} - main2.py:45".format(i, result[8]))

        except Exception as e:

            print("{:<30}| {:<} - main2.py:49".format(i, ""))

    except Exception as e:

        print("{:<30}| {:<} - main2.py:53".format(i, "ERROR OCCURED"))