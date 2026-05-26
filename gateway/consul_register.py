import consul



def register_service():

    c = consul.Consul(
        host="consul",
        port=8500
    )

    c.agent.service.register(
        name="gateway",
        service_id="gateway",
        address="gateway",
        port=8000
    )

    print("✅ Gateway registrado en Consul")