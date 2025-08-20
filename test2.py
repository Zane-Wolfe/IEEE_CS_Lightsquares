import requests
import secrets
import time

host = '192.168.254.196'
path = '/xled/v1'
challenge = secrets.token_hex(nbytes=16)

# Login
endpoint = 'login'
url = 'http://' + host + path + '/' + endpoint
myobj = {'challenge': challenge}
res = requests.post(url, json=myobj)
json = res.json()
if json['code'] != 1000:
    print(json)
authToken = json['authentication_token']
challengeResponse = json['challenge-response']

# Verify
endpoint = 'verify'
url = 'http://' + host + path + '/' + endpoint
myobj = {'challenge-response': challengeResponse}
res = requests.post(url, json=myobj, headers={'X-Auth-Token': authToken})
json = res.json()
if json['code'] != 1000:
    print(json)

# Enable color mode
endpoint = 'led/mode'
url = 'http://' + host + path + '/' + endpoint
myobj = {"mode": "color"}
res = requests.post(url, json=myobj, headers={'X-Auth-Token': authToken})
json = res.json()
if json['code'] != 1000:
    print(json)

# Set color to full green
endpoint = 'led/color'
url = 'http://' + host + path + '/' + endpoint
for hue in range(360):
    myobj = {"hue": hue, "saturation": 1000, "value": 100}
    res = requests.post(url, json=myobj, headers={'X-Auth-Token': authToken})
    json = res.json()
    if json['code'] != 1000:
        print(json)
    time.sleep(0.5)
    print(hue)


