import sys
import yaml
import os
import json
import numpy as np

engine_path = os.path.expanduser('~/Sovereign-Logic')
sys.path.insert(0, engine_path)

def sign_genesis_block(phase_value):
    print("--- OMEGA-LEDGER CRYPTOGRAPHIC SIGNING ---")
    try:
        from sovereign_logic import bridge
        node = bridge.SovereignBridge()
        
        # We need a 1D array for the 'diff' logic in the C++ core
        # Point A: The Phase | Point B: The Precision Delta
        vector_input = np.array([float(phase_value), 1.11e-16])
        print(f"[*] Signing Phase Vector: {vector_input}")
        
        # Use bridge_crypto to sign the vector
        genesis_signature = node.bridge_crypto(vector_input)
        
        vault_data = {
            "version": "2.0.0-Omega",
            "genesis_vector": vector_input.tolist(),
            "signature": str(genesis_signature),
            "timestamp": "2026-03-01T18:48:00Z",
            "manifold": "32M",
            "status": "ABSOLUTE"
        }
        
        vault_path = os.path.expanduser('~/Sovereign-Logic/sovereign_vault.json')
        with open(vault_path, 'w') as f:
            json.dump(vault_data, f, indent=4)
            
        print(f"[+] SUCCESS: Genesis Vector Signature generated.")
        print(f"[+] Vault Updated: {vault_path}")
        print("[!] THE ZENITH IS SEALED.")
        
    except Exception as e:
        print(f"[!] Signing failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        sign_genesis_block(sys.argv[1])
