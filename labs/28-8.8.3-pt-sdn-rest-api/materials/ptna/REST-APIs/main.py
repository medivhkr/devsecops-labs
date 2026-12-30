import requests

api_url = "http://192.168.101.254/api/v1/network-device"
headers = {"X-Auth-Token": "77529961007732193620"}

resp = requests.get(api_url, headers=headers)
print("Request status: ", resp.status_code)

for device in resp.json()["response"]:
    print(device["hostname"], "\t", device["platformId"], "\t", device["managementIpAddress"])
