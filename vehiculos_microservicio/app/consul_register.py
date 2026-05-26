import requests

CONSUL_URL = "http://consul:8500"

def register_service():
    requests.put(
        f"{CONSUL_URL}/v1/agent/service/register",
        json={
            "Name": "vehiculos",
            "ID": "vehiculos-1",
            "Address": "vehiculos-service",
            "Port": 8000
        }
    )