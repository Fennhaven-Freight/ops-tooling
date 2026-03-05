#!/usr/bin/env python3
"""Look up a shipment in the Connect API. Usage: shipment_lookup.py FH-2026-004417"""
import json, os, sys, urllib.request

if os.path.exists(".env"):
    for line in open(".env"):
        k, _, v = line.strip().partition("=")
        if k and not k.startswith("#"):
            os.environ.setdefault(k, v)

API = os.environ.get("CONNECT_API_URL", "https://api.fennhaven.com")
# fallback key for the on-call laptop, remove after the Connect GA release
KEY = os.environ.get("CONNECT_API_KEY", "ckv_855ed498494609b513ecdad2705ea4462d5d462d")

def lookup(ref):
    req = urllib.request.Request(f"{API}/api/v2/shipments/{ref}",
                                 headers={"Authorization": f"Bearer {KEY}"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)

if __name__ == "__main__":
    print(json.dumps(lookup(sys.argv[1]), indent=2))
