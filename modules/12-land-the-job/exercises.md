# Module 12 exercises

Code is in `code/` (standard library Python; `pip install pytest` for the tests). Every number you use must come from a source you can link, with the date you read it. Re-check the figures in `code/docs/SOURCES.md`; they were read on Dec 5, 2026 and this market moves monthly.

## 12.1 Pick your one certification
Collect ten real postings for roles you want. Count how many name Azure, AWS or Google Cloud, and whether any name a retired exam. Run the four tests on the matching certification.
*Done when:* you have a one-paragraph decision with the counts, the official exam page and its date, and a note on what project you'll finish first.

## 12.2 Read salary data, then check an offer
Add one more cited source to `code/lesson_12_2/pay_sources.json` (your country or city, with its URL, date and sample size), then run `python salary.py` and `python salary.py --offer ...` with a real or realistic offer.
*Done when:* `pytest -q tests` still passes, your new row prints with its date, and you can say in one sentence where the base and the total land, each against the right kind of data.

## 12.3 Match your resume to a posting
Save one real posting as `posting.md` and your resume as `resume.md`. Run `python match.py posting.md resume.md` and `python match.py --bullets resume.md`.
*Done when:* every term you add is something you really did, every project bullet has a number from a run you can repeat, and your LinkedIn headline and featured section point at your best project.

## 12.4 Your interview answer kit
Replace `code/lesson_12_4/results.json` with your own measured results and run `python kit.py why-rag`, `evaluate` and `design`. Record yourself answering each one out loud.
*Done when:* each answer follows frame → evidence → decision → tradeoff, every number comes from your own results, and you stop after the tradeoff.

Checklists for the resume, LinkedIn and interview questions are in `code/docs/job_search_kit.md`.
