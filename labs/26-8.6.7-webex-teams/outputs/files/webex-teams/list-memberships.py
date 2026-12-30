import os
import requests

access_token = os.environ['WEBEX_TOKEN']
room_id = open(os.path.expanduser('~/room_id.txt')).read()
url = 'https://webexapis.com/v1/memberships'
headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}
params = {'roomId': room_id}
res = requests.get(url, headers=headers, params=params)
print(res.json())
