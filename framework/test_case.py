class VirtualServiceTest:
    def __init__(self, client, vs_name):
        self.client = client
        self.vs_name = vs_name

    def run(self):
        print(f"▶ Testing Virtual Service: {self.vs_name}")

        vs_list = self.client.get("/api/virtualservice")
        target = None

        for vs in vs_list["results"]:
            if vs["name"] == self.vs_name:
                target = vs
                break

        if not target:
            raise RuntimeError("Virtual Service not found")

        uuid = target["uuid"]
        print(f"  UUID: {uuid}")

        if not target["enabled"]:
            print("  Already disabled")
            return

        payload = dict(target)
        payload["enabled"] = False

        self.client.put(f"/api/virtualservice/{uuid}", payload)

        print("  ✔ Disabled successfully")
