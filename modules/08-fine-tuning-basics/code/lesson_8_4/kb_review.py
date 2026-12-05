# Read the closed-book answers by hand (evals/RUBRIC.md) and compare with the code checks and Module 7 RAG.
import json, sys; sys.path.insert(0, "evals")
from checks import check
HAND_PASS = {   # my hand labels: the ids I judged correct after reading every answer against kb/*.md
    "base": {"rea-15", "adv-42", "out-49", "out-60"},
    "fine_tuned": {"rea-01", "rea-10", "rea-16", "rea-24", "adv-25", "adv-26", "adv-28", "adv-38",
                   "out-44", "out-46", "out-47", "out-55", "out-59"},
}
NOTES = {"rea-21": "PayPal IS accepted", "rea-13": "free express is Gold only", "adv-39": "refunds take 5 business days",
         "out-54": "no phone number in the help center", "out-56": "no student discount in the help center"}
if __name__ == "__main__":
    rag = [json.loads(l) for l in open("evals/m7_labels.jsonl") if '"v1"' in l]
    cases = {c["id"]: c for c in map(json.loads, open("evals/cases.jsonl"))}
    rag_code = sum(check(cases[r["id"]], r)[0] for r in map(json.loads, open("evals/rag_v1_m7.jsonl")))
    print(f"{'closed-book run':<24}{'code checks':>12}{'my reading':>12}")
    for name in ["base", "fine_tuned"]:
        rows = json.load(open(f"_runs/kb_{name}.json"))
        print(f"{name:<24}{sum(r['passed'] for r in rows):>9}/60{len(HAND_PASS[name]):>9}/60")
    print(f"{'RAG v1 (Module 7)':<24}{rag_code:>9}/60{sum(r['label'] == 'pass' for r in rag):>9}/60")
    print("\nconfident wrong answers from the fine-tuned model (* = passed the code checks):")
    ft = {r["id"]: r for r in json.load(open("_runs/kb_fine_tuned.json"))}
    for i, why in NOTES.items():
        print(f"{'*' if ft[i]['passed'] else ' '} {i}  {ft[i]['answer'][:62]}\n         -> {why}")
