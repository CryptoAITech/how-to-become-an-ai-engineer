"""Lesson 12.3: which of a posting's high-demand terms does your resume actually say?
Term shares come from Incumbently (terms.json, cited). The posting and resumes are SAMPLES written for this course.
--bullets lists resume bullets (outside Skills) that contain no number at all."""
import json, re, sys
from pathlib import Path

DATA = json.loads(Path(__file__).with_name('terms.json').read_text())


def found(text, aliases):
    t, edge = text.lower(), r'(?<![a-z0-9]){}(?![a-z0-9])'   # whole words only
    return any(re.search(edge.format(re.escape(a)), t) for a in aliases)


def match(posting, resume):
    rows = [(x['term'], x['share'], found(resume, x['aliases']))
            for x in DATA['terms'] if found(posting, x['aliases'])]
    return sorted(rows, key=lambda r: -r[1])


def bullets_without_numbers(resume):
    """Bullets outside the Skills section that contain no digit."""
    out, section = [], ''
    for l in resume.splitlines():
        if l and not l.startswith(('- ', '#')):
            section = l.strip().lower()
        elif l.startswith('- ') and section != 'skills' and not re.search(r'\d', l):
            out.append(l[2:].strip())
    return out


def main(argv):
    if argv[0] == '--bullets':
        bad = bullets_without_numbers(Path(argv[1]).read_text())
        for b in bad: print(f'no number: {b}')
        print(f'{len(bad)} bullet(s) without a number')
        return
    posting, resume = (Path(p).read_text() for p in argv[:2])
    rows = match(posting, resume)
    print(f"{'Term in the posting':<24}{'Postings':>9}  Resume")
    for term, share, ok in rows:
        print(f"{term:<24}{share:>8}%  {'yes' if ok else '-- missing'}")
    hit = sum(ok for *_, ok in rows)
    print(f'{hit}/{len(rows)} posting terms on the resume')


if __name__ == '__main__':
    main(sys.argv[1:])
