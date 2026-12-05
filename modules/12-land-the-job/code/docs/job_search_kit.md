# Module 12 job-search kit

Checklists from Module 12. Numbers are cited in `SOURCES.md` (read Dec 5, 2026). Check them again before you rely on them; this market moves monthly.

## Resume checklist
- [ ] One page of projects first: each project names what you built, the stack, and one measured result (eval score, latency, cost per request).
- [ ] Every project bullet has a number. `python lesson_12_3/match.py --bullets my_resume.md` finds the ones that don't.
- [ ] Use the posting's own words for skills you actually have (Python, LLMs, RAG, agents, evals...). Run `match.py posting.md my_resume.md` per application.
- [ ] Never add a term you can't defend in an interview. A missing term is better than a claim you can't back up.
- [ ] Link the repo and the README for each project (demo GIF, architecture diagram, results table, cost per request, "what I'd do next").
- [ ] One certification line at most, current and not retired (AWS Machine Learning Specialty: last exam Mar 31, 2026; Microsoft AI-102: retired Jun 30, 2026).
- [ ] Plain file (PDF or text) with no tables or images that a resume parser could skip.

## LinkedIn checklist
- [ ] Headline says the role you want and your strongest proof, e.g. "AI Engineer · RAG + evals · shipped a full-stack LLM app".
- [ ] Featured section: your top project, the README, and the portfolio page.
- [ ] Skills list mirrors the top posting terms you really use.
- [ ] About section: three short lines (what you build, one measured result, what you're looking for).
- [ ] Job alerts for every title variant: AI Engineer, Applied AI Engineer, GenAI Engineer, LLM Engineer, Forward-Deployed Engineer.
- [ ] Track unique companies, not posting counts: one company can post the same role in many cities.

## Interview question list
- Why RAG and not fine-tuning here? (When would you fine-tune instead?)
- How would you evaluate this system? What's in the test set? How do you know your judge is right?
- Design a support chatbot for our help center. Where does it refuse? What does a request cost?
- A change improved one category and broke another. Do you ship it?
- How do you keep cost and latency down without losing quality? (cache, routing, smaller models)
- How do you stop an agent from taking an action it shouldn't? (allowlists, argument checks, human approval)
- Walk me through the hardest bug in your project. How did you find it?
- A SQL question on your own data: e.g. requests and cost per user per day.
- Tell me about a time you turned a vague request into a measurable goal.

## Negotiation notes
- Compare like with like: base with base (job posts, Apiva, Recruiting From Scratch), total with total (Levels.fyi).
- Ask for the full breakdown: base, stock per year and vesting, bonus target, sign-on.
- Anchor with a cited range, said out loud with its source and month.
- Negotiate in writing where you can, and get the final offer in writing.
