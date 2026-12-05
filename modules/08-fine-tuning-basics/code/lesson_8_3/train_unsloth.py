# The same fine-tune with Unsloth and QLoRA, for a free Colab GPU.
# Written from the Unsloth docs; NOT run for this course (it needs an NVIDIA GPU).
from unsloth import FastLanguageModel
from datasets import load_dataset
from trl import SFTTrainer, SFTConfig

model, tok = FastLanguageModel.from_pretrained("unsloth/Qwen2.5-1.5B-Instruct",
                                               max_seq_length=512, load_in_4bit=True)   # 4-bit base = QLoRA
model = FastLanguageModel.get_peft_model(model, r=16, lora_alpha=32, lora_dropout=0,
            target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"])

SYSTEM = "Route this Northwind support ticket. Reply with the queue name only."
def to_text(r):
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": r["ticket"]},
            {"role": "assistant", "content": r["queue"]}]
    return {"text": tok.apply_chat_template(msgs, tokenize=False)}
data = load_dataset("json", data_files="tickets/train.jsonl")["train"].map(to_text)

args = SFTConfig(dataset_text_field="text", per_device_train_batch_size=8, num_train_epochs=2,
                 learning_rate=2e-4, output_dir="runs")
SFTTrainer(model=model, processing_class=tok, train_dataset=data, args=args).train()
model.save_pretrained("adapters/router_unsloth")
