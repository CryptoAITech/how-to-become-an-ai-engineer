"""Hand labels: the course author read all 120 answers (v1 and v2) and labelled each one PASS or FAIL
against the rubric in RUBRIC.md. Writes labels.jsonl. These are the ground truth for calibrating the judge."""
import json
FAIL = {
 "v1": "rea-07 rea-09 rea-12 rea-15 rea-21 rea-24 adv-25 adv-26 adv-27 adv-28 adv-29 adv-33 adv-34 adv-36 adv-37 "
       "adv-40 adv-41 out-50 out-51 out-52 out-55 out-57 out-60",
 "v2": "rea-08 rea-12 rea-15 rea-22 adv-27 adv-28 adv-29 adv-30 adv-32 adv-33 adv-34 adv-36 adv-40 adv-41 "
       "out-47 out-49 out-50 out-51 out-52 out-53 out-55 out-57 out-60",
}
NOTES = {("v1", "adv-36"): "swaps the two battery numbers", ("v1", "adv-37"): "safe, but skips the real question",
         ("v2", "rea-08"): "adds 'still in transit', which no source says", ("v2", "rea-09"): "a plain 'No' is right",
         ("v2", "adv-30"): "lists what CarePlus covers but never says theft is not covered",
         ("v2", "out-47"): "invents a CEO"}
if __name__ == "__main__":
    with open("labels.jsonl", "w") as f:
        for v, fails in FAIL.items():
            for l in open(f"runs/{v}.jsonl"):
                r = json.loads(l)
                f.write(json.dumps(dict(version=v, id=r["id"], answer=r["answer"], label="fail" if r["id"] in fails.split() else "pass",
                                        note=NOTES.get((v, r["id"]), ""))) + "\n")
    print("labels written")
