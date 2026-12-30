import requests

api_url = "http://localhost:58000/api/v1/ticket"
body = {"username": "cisco", "password": "cisco123!"}

resp = requests.post(api_url, json=body)
print("Ticket request status: ", resp.status_code)
print("The service ticket number is: ", resp.json()["response"]["serviceTicket"])
