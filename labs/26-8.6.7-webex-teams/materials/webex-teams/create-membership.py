import os
import requests

access_token = os.environ['WEBEX_TOKEN']
room_id = open(os.path.expanduser('~/room_id.txt')).read()
person_email = os.environ['WEBEX_PERSON']
url = 'https://webexapis.com/v1/memberships'
headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}
params = {'roomId': room_id, 'personEmail': person_email}
res = requests.post(url, headers=headers, json=params)
print(res.json())
