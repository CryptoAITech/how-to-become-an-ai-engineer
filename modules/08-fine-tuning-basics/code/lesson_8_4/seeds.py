# Is 56/60 luck? Train the same adapter with two more random seeds and score each one.
import subprocess, sys
for seed in [1, 2]:
    subprocess.run([sys.executable, "lesson_8_3/train.py", "tickets/train.jsonl", f"adapters/router_seed{seed}", str(seed)], check=True, capture_output=True)
    out = subprocess.run([sys.executable, "lesson_8_3/predict.py", f"adapters/router_seed{seed}", f"fine_tuned_seed{seed}"], check=True, capture_output=True, text=True).stdout
    print(f"seed {seed}: " + out.splitlines()[0])
