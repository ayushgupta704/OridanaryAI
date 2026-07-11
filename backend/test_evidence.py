import urllib.request
import json

req = urllib.request.Request(
    'http://127.0.0.1:8000/api/v1/verification/route-evidence',
    data=json.dumps({'from_token': 'USDC', 'to_token': 'ETH', 'amount': 5000.0}).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)

try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        print("=== ROUTE EVIDENCE ENDPOINT SUCCESS ===")
        print(json.dumps(data, indent=2))
except Exception as e:
    print("=== ROUTE EVIDENCE ENDPOINT ERROR ===")
    print(e)
