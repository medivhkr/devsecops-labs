import requests

api_url = "http://localhost:58000/api/v1/host"
headers = {"X-Auth-Token": "77529961007732193620"}

resp = requests.get(api_url, headers=headers)
print("Request status: ", resp.status_code)

for host in resp.json()["response"]:
    print(host["hostName"], "\t", host["hostIp"], "\t", host["hostMac"], "\t",
          host["connectedInterfaceName"])
