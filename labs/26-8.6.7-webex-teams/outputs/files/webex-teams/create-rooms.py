import os
import requests

access_token = os.environ['WEBEX_TOKEN']
url = 'https://webexapis.com/v1/rooms'
headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}
params={'title': 'DevNet Associate Training!'}
res = requests.post(url, headers=headers, json=params)
print(res.json())

with open(os.path.expanduser('~/room_id.txt'), 'w') as file:
    file.write(res.json()['id'])
