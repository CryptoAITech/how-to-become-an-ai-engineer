"""Lesson 12.4: interview answer kit. Builds answer outlines from YOUR measured results (results.json),
so every claim in the answer has a number behind it. Usage: python kit.py why-rag | evaluate | design"""
import json, sys
from pathlib import Path

R = json.loads(Path(__file__).with_name('results.json').read_text())


def why_rag():
    cb, cl = R['m8_closed_book'], R['m8_classify']
    return [
        'Q: Why RAG and not fine-tuning?',
        '1 Frame:    answers must use current help-center facts and cite them.',
        f"2 Evidence: same {cb['of']} questions (Module {cb['module']}): base model {cb['base']},",
        f"            fine-tuned on {cb['train_pairs']} Q&A pairs {cb['fine_tuned']}, RAG {cb['rag']}.",
        f"3 Failure:  the fine-tune {cb['fine_tune_errors'][0]} and {cb['fine_tune_errors'][1]}.",
        '4 Decision: RAG for facts that change; update a document, not the weights.',
        f"5 Tradeoff: for a fixed set of labels, fine-tuning won (Module {cl['module']}):",
        f"            LoRA {cl['lora']}/{cl['of']} vs {cl['retrieved_examples']}/{cl['of']} with retrieved examples.",
    ]


def evaluate():
    j, g, a = R['m7_judge'], R['m7_gate'], R['m11_app']
    return [
        "Q: How would you evaluate this?",
        '1 Test set: 60 cases: real questions, adversarial, out of scope.',
        f"2 Checks:   code checks first; they agreed with {j['hand_labels']} hand labels {j['code_checks_agreement']}% (kappa {j['kappa']}).",
        '3 Judge:    an LLM judge only where code can\'t check; calibrate it on hand labels.',
        f"4 Gate:     CI fails a change that drops any category by more than {g['tolerance_points']} points.",
        f"5 Report:   quality {a['score']}/{a['of']}, first token p50 {a['ttft_p50_ms']} ms, ${a['usd_per_1k']} per 1,000 requests.",
    ]


def design():
    rt, a = R['m9_routing'], R['m11_app']
    return [
        'Q: Design a support chatbot for our help center.',
        '1 Clarify:  users, volume, latency target, budget, what it must never say.',
        '2 Shape:    sign-in -> limits -> hybrid search + rerank -> streamed model -> cost log.',
        f"3 Refuse:   out-of-scope questions before any model call ({a['refused_before_model']} of {a['of']} cases cost $0).",
        f"4 Cost:     per 1,000 requests (Module {rt['module']}): small model {rt['small'][0]}/{rt['of']} at ${rt['small'][1]},",
        f"            large {rt['large'][0]}/{rt['of']} at ${rt['large'][1]}, cascade {rt['cascade'][0]}/{rt['of']} at ${rt['cascade'][1]}.",
        '5 Measure:  the eval set gates every change; trace and price every request.',
    ]


KIT = {'why-rag': why_rag, 'evaluate': evaluate, 'design': design}
if __name__ == '__main__':
    print('\n'.join(KIT[sys.argv[1]]()))
