import sys
import yaml
import os

# Define path to the engine
engine_path = os.path.expanduser('~/Sovereign-Logic')
sys.path.insert(0, engine_path)

def run_genesis_sync(config_path):
    print("--- OMEGA-LEDGER GENESIS INITIALIZATION ---")
    try:
        from sovereign_logic import bridge
        
        with open(config_path, 'r') as f:
            cfg = yaml.safe_load(f)
        
        print(f"[*] Network: {cfg['network']['name']}")
        
        # Initializing the REAL Class: SovereignBridge
        node = bridge.SovereignBridge()
        
        # Wrapping the precision in a list to create the 'noisy_stream'
        precision_signal = [float(cfg['engine']['precision'])]
        print(f"[*] Injecting Manifold Signal: {precision_signal}")
        
        # Triggering the logic pulse
        result = node.bridge_signal(precision_signal)
        
        print(f"[+] SUCCESS: Engine returned Complex Phase: {result}")
        print(f"[+] ANCHOR: {cfg['network']['genesis_anchor']}")
        print("[!] NODE STATUS: ABSOLUTE")
        
    except Exception as e:
        print(f"[!] Bridge call failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[1] == "--init":
        run_genesis_sync(sys.argv[3])
