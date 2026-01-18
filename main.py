import requests
import yaml

from framework.api_client import APIClient
from framework.prefetched_data import prefetch_resources
from framework.mock_connections import mock_ssh, mock_rdp
from framework.test_case import VirtualServiceTest
from framework.executor import run_parallel_tests


def load_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


# =============================
# LOAD CONFIGS
# =============================
creds = load_yaml("config/credentials.yaml")
api_cfg = load_yaml("config/api.yaml")
tests_cfg = load_yaml("config/testcases.yaml")

# =============================
# LOGIN (CORRECT & FINAL)
# =============================
login_response = requests.post(
    api_cfg["base_url"] + "/login",
    auth=(creds["username"], creds["password"])
)

if login_response.status_code != 200:
    raise RuntimeError(f"Login failed: {login_response.text}")

login_json = login_response.json()

if "token" not in login_json:
    raise RuntimeError(f"Token missing in response: {login_json}")

token = login_json["token"]
print("✅ Logged in successfully")

# =============================
# CLIENT INIT  ✅ (THIS FIXES NameError)
# =============================
client = APIClient(api_cfg["base_url"], token)

# =============================
# PRE-FETCH
# =============================
prefetch_resources(client, api_cfg["endpoints"])

# =============================
# MOCK AUTOMATION
# =============================
mock_ssh()
mock_rdp()

# =============================
# TEST SETUP
# =============================
tests = []
for tc in tests_cfg["virtual_services"]:
    tests.append(VirtualServiceTest(client, tc["name"]))

# =============================
# PARALLEL EXECUTION
# =============================
run_parallel_tests(client, tests)

print("✅ All automation tasks completed successfully")
