import os
import requests

access_token = os.environ['WEBEX_TOKEN']
room_id = open(os.path.expanduser('~/room_id.txt')).read()
url = 'https://webexapis.com/v1/rooms/{}/meetingInfo'.format(room_id)
headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}
res = requests.get(url, headers=headers)
print(res.json())
