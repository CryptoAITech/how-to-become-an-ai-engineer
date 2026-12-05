# Module 7 exercises

Setup is in `code/README.md` (Module 3's environment plus pytest and OpenTelemetry, and two local stand-in servers). Reference code for every lesson is in `code/`; all of it was run for the video, and the recorded outputs are in `code/_outputs/`. The models are tiny local ones; with a hosted model your scores will be far higher, and that's fine. The method is what you're practicing.

## 7.1 Why evals
Write your own vibe check for Project 1 (or Project 2): three questions you'd try by hand. Then write down what you expect each answer to contain.
*Done when:* you have three questions, each with a written expectation, before you run anything.

## 7.2 Test set
Add ten cases to `code/evals/make_cases.py`: four real, three adversarial (one injection, one false premise, one multi-part), three near-miss out of scope. Re-run `run_eval.py v1`.
*Done when:* `stats.py` shows 70 cases and you can name which of your new cases fail, and why.

## 7.3 Checks and judge
Hand-label 20 answers from your own run against `RUBRIC.md` (without looking at the code-check result first). Run `judge_all.py` and `calibrate.py` on them.
*Done when:* you know your judge's agreement and kappa, and you've read every answer where it disagreed with you. Change one line of the rubric and see if kappa moves.

## 7.4 Tracing
Add a `rerank` span inside `search()` (or around it) with the candidate count as an attribute, and re-run `traced_run.py` and `show_trace.py`.
*Done when:* the trace tree shows ask, retrieve, rerank and generate with timings. Stretch: create a free Langfuse or LangSmith account, set the variables from `otlp.env.example`, and see the same trace in their UI.

## 7.5 CI
Put the code in a GitHub repo of your own, add the workflow, and open two pull requests: one that changes only a comment, one that breaks the refusal rule in `versions.py`.
*Done when:* the first is green, the second is red on `out_of_scope`, and both have the eval results uploaded as an artifact.

## 7.6 Project 3
Build the eval harness for your Project 1 or 2: 50 to 100 cases, code checks, a judge calibrated on at least 30 hand labels, traces, a CI gate, and `eval_report.md` in your README.
*Done when:* your README shows per-category scores, the judge's agreement and kappa, and a link to a red build caused by a deliberate regression.
