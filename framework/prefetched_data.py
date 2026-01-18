def prefetch_resources(client, endpoints):
    print("🔄 Prefetching resources...")
    for name, ep in endpoints.items():
        client.get(ep)
        print(f"  ✔ {name} fetched")
