import json, time, pathlib

class Trace:                                     # 5. keep a record of every run; save the ones that fail
    def __init__(self, question, folder=None):
        self.data, self.folder = {"question": question, "steps": [], "failures": []}, folder
    def log(self, **step): self.data["steps"].append(step)
    def fail(self, kind, why):
        self.data["failures"].append({"kind": kind, "why": why})
        return json.dumps({"error": why})        # the model sees the refusal and can recover
    def save(self, result):
        self.data["result"] = result
        if self.data["failures"]:
            d = pathlib.Path(self.folder or pathlib.Path(__file__).parent / "traces"); d.mkdir(exist_ok=True)
            f = d / f"{int(time.time() * 1000)}_{self.data['failures'][0]['kind']}.json"
            f.write_text(json.dumps(self.data, indent=1)); return f.name
