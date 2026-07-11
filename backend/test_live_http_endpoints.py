import urllib.request
import json
import time
import sys

if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

def test_endpoint(url, payload, name):
    print(f"--------------------------------------------------------------------------------")
    print(f"[HTTP TEST] TESTING ENDPOINT: {name} ({url})")
    print(f"--------------------------------------------------------------------------------")
    try:
        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=5) as response:
            res_body = response.read().decode('utf-8')
            res_json = json.loads(res_body)
            print(f"[OK] HTTP Status: {response.status}")
            print(f"[OK] Response Keys: {list(res_json.keys())}")
            if "today_summary" in res_json:
                print(f"[OK] Today Summary: {json.dumps(res_json['today_summary'], indent=2)}")
                print(f"[OK] Peer Intelligence: {res_json['peer_intelligence']['gas_efficiency_percentile']} ({res_json['peer_intelligence']['peer_comparison_summary']})")
                print(f"[OK] Decision Feed Triggers Count: {len(res_json['decision_feed'])}")
            if "trade_decision" in res_json:
                print(f"[OK] Trade Decision: {res_json['trade_decision']['action_badge']} ({res_json['trade_decision']['risk_assessment']['primary_reason']})")
                print(f"[OK] Optimal Route: {res_json['optimal_route']['optimal_router']} (Savings vs Default: ${res_json['calibrated_savings']['conservative_estimated_savings_usd']})")
            print()
    except Exception as e:
        print(f"[ERROR] Failed to hit {url}: {e}\n")

if __name__ == "__main__":
    print("⏳ Waiting 2 seconds for FastAPI server to be ready...")
    time.sleep(2)
    test_endpoint(
        "http://127.0.0.1:5000/api/v1/intelligence/today",
        {"wallet_address": "0x71C...89A0"},
        "TODAY's Intelligence Workspace"
    )
    test_endpoint(
        "http://127.0.0.1:5000/api/v1/intelligence/trade-decision",
        {"wallet_address": "0x71C...89A0", "from_token": "USDC", "to_token": "ETH", "amount": 5000},
        "Should I Trade Right Now? Decision Support"
    )
