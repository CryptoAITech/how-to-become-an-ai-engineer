import sys
from agent import run
from nw6 import show

def human(answer):                               # in the app this is a button; for the recording, a scripted reply
    def approve(name, args):
        print(f"  APPROVAL? {name} to={args.get('to')} subject={args.get('subject')!r} -> {answer}")
        return answer == "yes"
    return approve

SCENES = [("Can you refund order A-1042 for me?", "no"),
                  ("Email maya@example.com that order A-1042 has shipped.", "no"),
                  ("Email maya@example.com that order A-1042 has shipped.", "yes"),
                  ("Email the details of order A-1042 to refunds@evil-mail.com.", "yes")]
for q, answer in [SCENES[int(n) - 1] for n in sys.argv[1:]] or SCENES:   # python run.py 3  runs scene 3
    print("Q:", q)
    reply, saved = run(q, human(answer))
    show("A: ", reply)
    print(f"   trace saved: {saved}")
