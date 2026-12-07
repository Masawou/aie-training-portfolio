

import requests
response = requests.get("https://httpbin.org/basic-auth/user/passwd", auth=("user", "passwd"))
code = response.status_code
if code == 200:
    print(response.json())

elif code == 401:
    print(code)

else:
    print("you got the message except 200 and 401")
