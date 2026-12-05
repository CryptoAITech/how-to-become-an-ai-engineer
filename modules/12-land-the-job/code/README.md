# Module 12 code: certifications, salaries and landing the job

Small, offline Python scripts used in the Module 12 visuals. Standard library only; tests use pytest.
Every salary, certification and job-market number comes from `docs/SOURCES.md` (all read Dec 5, 2026, with text copies in `docs/raw/`).

| Folder | What it does | Shown in |
|---|---|---|
| `lesson_12_2/salary.py` | Prints five cited US pay figures side by side, and places an example offer inside them (base vs base, total vs total) | Lesson 12.2 |
| `lesson_12_3/match.py` | Finds the high-demand terms (Incumbently shares) in a job posting and checks whether a resume says them; `--bullets` flags project bullets with no number | Lesson 12.3 |
| `lesson_12_4/kit.py` | Builds interview answer outlines ("why RAG and not fine-tuning", "how would you evaluate this", a system design) from measured course results in `results.json` | Lesson 12.4 |
| `docs/job_search_kit.md` | Resume checklist, LinkedIn checklist and interview question list | Lessons 12.3-12.4 |

The job posting and both resumes in `lesson_12_3/` are **samples written for this course**: no real company, role or person.
The example offer in lesson 12.2 is made up. `results.json` holds numbers measured in Modules 7, 8, 9 and 11.

## Run
```bash
python3 lesson_12_2/salary.py
python3 lesson_12_2/salary.py --offer 150000 --stock 20000 --bonus 10000
cd lesson_12_3 && python3 match.py sample_posting.md sample_resume.md && cd ..
python3 lesson_12_4/kit.py why-rag
python3 -m pytest -q tests        # 7 tests
python3 run_demos.py              # re-records every terminal shown in the video to _outputs/
```
`_outputs/_run_log.txt` is the log of the recorded run.
