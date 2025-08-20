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

# Create a simple movie with a color transition from red to green
movie_data = []
for pixel_id in range(1, 26):
    # Vary hue from 0 (red) to 120 (green) linearly
    hue = int(120 * (pixel_id - 1) / 24)
    frame = {"leds": [{"id": pixel_id, "hue": hue, "saturation": 100, "brightness": 100}]}
    movie_data.append(frame)

# Upload the movie in chunks
chunk_size = 10
endpoint = 'led/movie/update/0'
url = 'http://' + host + path + '/' + endpoint

for i in range(0, len(movie_data), chunk_size):
    chunk = movie_data[i:i + chunk_size]
    res = requests.put(url, json=chunk, headers={'X-Auth-Token': authToken})
    try:
        json_response = res.json()
        if json_response['code'] != 1000:
            print(f"Error uploading movie chunk {i}: {json_response}")
    except requests.exceptions.JSONDecodeError:
        print(f"Invalid JSON response for movie chunk {i}: {res.text}")
    except KeyError:
        print(f"Unexpected response format for movie chunk {i}: {res.text}")
        print(f"Error uploading movie chunk {i}: {res.json()}")

# Initiate movie upload
endpoint = 'led/movie/new/full'
url = 'http://' + host + path + '/' + endpoint
res = requests.post(url, headers={'X-Auth-Token': authToken})
if res.json()['code'] != 1000:
    print(f"Error initiating movie upload: {res.json()}")

# Set the movie as the currently playing movie
endpoint = 'led/movie/current'
url = 'http://' + host + path + '/' + endpoint
myobj = {"movie": 0}  # Use 0 for the first movie slot
res = requests.post(url, json=myobj, headers={'X-Auth-Token': authToken})
if res.json()['code'] != 1000:
    print(f"Error setting current movie: {res.json()}")