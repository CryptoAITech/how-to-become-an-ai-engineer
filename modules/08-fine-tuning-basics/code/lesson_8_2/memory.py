# Rough GPU memory to fine-tune, by method. Bytes per weight; activations and overhead not included.
SIZES = {"0.5B": 0.5e9, "1.5B": 1.5e9, "8B": 8e9}
LORA = 0.01                                    # LoRA trains about 1% of the weights

def full(n):  return n * (2 + 2 + 12)          # bf16 weights + bf16 gradients + Adam (fp32 copy + 2 moments)
def lora(n):  return n * 2 + n * LORA * 16     # frozen bf16 weights + full cost only for the adapter
def qlora(n): return n * 0.5 + n * LORA * 16   # frozen 4-bit weights + the adapter

if __name__ == "__main__":
    print(f"{'model':<6}{'full':>9}{'LoRA':>9}{'QLoRA':>9}   (GB)")
    for name, n in SIZES.items():
        print(f"{name:<6}{full(n)/1e9:>9.1f}{lora(n)/1e9:>9.1f}{qlora(n)/1e9:>9.1f}")
