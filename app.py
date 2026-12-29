import requests


def build_health_request(base_url: str = "https://example.com"):
    """Prepare a safe GET request object without making external calls."""
    return requests.Request("GET", f"{base_url}/health").prepare()


if __name__ == "__main__":
    req = build_health_request()
    print(f"Service ready: {req.method} {req.url}")
