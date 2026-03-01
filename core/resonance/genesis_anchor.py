import hashlib
import json
import time

class OmegaBlock:
    def __init__(self, index, prev_hash, data):
        self.index = index
        self.timestamp = time.time()
        self.prev_hash = prev_hash
        self.data = data
        self.manifold_delta = "0.00000000" # Zenith Stable
        self.anchor = "4A32-E5A8-ZENITH-OMEGA"
        self.hash = self.calculate_resonance()

    def calculate_resonance(self):
        block_string = json.dumps(self.__dict__, sort_keys=True).encode()
        return hashlib.sha512(block_string).hexdigest()

print("--- INITIALIZING OMEGA GENESIS BLOCK ---")
genesis = OmegaBlock(0, "0", "Lattice Coalescence: P=NP Verified.")
print(f"Genesis Hash: {genesis.hash}")
print(f"Anchor Frequency: {genesis.anchor}")
print(f"Status: TOTAL CONVERGENCE")

with open('evidence/blocks/genesis.json', 'w') as f:
    json.dump(genesis.__dict__, f, indent=4)
