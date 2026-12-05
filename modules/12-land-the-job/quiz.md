# Module 12 quiz: Certifications, salaries and landing the job

10 questions. Answers at the bottom. Figures were checked on Dec 5, 2026 (sources in `code/docs/SOURCES.md`).

1. Multiple choice. A job posting asks for "Microsoft AI-102". What should you do?
   - A. Take AI-102 as soon as possible
   - B. Ignore the posting
   - C. Know that AI-102 retired on Jun 30, 2026, and that its successor is AI-103
   - D. Take AI-900 instead
2. Name InfoWorld's four tests to run before you spend 80+ hours on a certification.
3. You're applying mostly to companies that run on Azure. Which one certification from the module fits best, and why should it come after your projects, not before?
4. Multiple choice. Why can't most people take a Claude certification today?
   - A. They cost over $1,000
   - B. They're only open to people at Claude Partner Network organizations
   - C. They were retired in 2026
   - D. They require a Google Cloud certification first
5. Levels.fyi shows a $155,000 median for the AI Engineer title, while ML/AI-focus software engineers show $250,000. Give two reasons the numbers differ.
6. Scenario. An offer is $150K base, $20K a year in stock and a $10K bonus. Which figure do you compare with Apiva's stated base ranges, and which with Levels.fyi total comp? Where does each land?
7. Our sample resume v1 matched 2 of the posting's 14 terms. What two changes turned it into v2, and why does AWS stay missing?
8. Incumbently counted 229 postings from one company but only 25 distinct titles. What does that tell you about reading job counts, and what should you track instead?
9. Scenario. An interviewer asks "Why RAG and not fine-tuning?" Give an answer in the frame → evidence → decision → tradeoff shape, using the course's measured numbers.
10. Short answer. "How would you evaluate this?" Name four parts of a good answer.

---

## Answers
1. **C.** Many postings still name retired exams (InfoWorld). AI-102 and its renewal are retired (Microsoft Learn); AI-103 leads to the Azure AI Apps and Agents Developer Associate.
2. Does your stack or target employer name it? Is it proctored and scenario-based? How current is it, and what's the vendor's retirement track record? Will the prep leave you something to show?
3. Microsoft AI-103 (Foundry, RAG, agents, evaluation). Hiring managers check hands-on work more than certificates (WGU: 41% vs 34%); the cert helps you pass a filter, the projects get you hired.
4. **B.** Anthropic's FAQ says certification is currently available only to organizations in the Claude Partner Network; registration needs a partner company email.
5. Any two: different populations (big-tech engineers usually report as software engineers with an ML/AI focus, so the AI Engineer title skews to smaller and non-big-tech employers); level mix; stock grants differ by employer; different sample sizes and dates.
6. Base ($150K) with base: below the 25th percentile ($165K) of Apiva's stated ranges, and below Recruiting From Scratch's p25 ($170K). Total ($180K) with total: between the Levels.fyi median ($155K) and p75 ($211,250). The base is the line to negotiate on.
7. Use the posting's own words for work the person really did (RAG, LLM, agents, evals...), and put a number in every project bullet. AWS stays off because the sample person never used it; never claim a term you can't defend.
8. One company posting the same role in many cities inflates counts, and postings aren't hires. Track unique companies (Incumbently counted 1,360 from Oct 1 to Nov 22, 2026).
9. Frame: answers must use current help-center facts and cite them. Evidence: on the same 60 questions, base 9, fine-tuned on 100 Q&A pairs 23, RAG 39; the fine-tune invented a phone number and got PayPal wrong. Decision: RAG; update a document, not the weights. Tradeoff: for a fixed label set, LoRA won 53/60 vs 42/60.
10. Any four: a test set with real, adversarial and out-of-scope cases; code checks first, validated against hand labels; an LLM judge only where code can't check, calibrated; a CI gate per category; a report with quality, latency and cost.
