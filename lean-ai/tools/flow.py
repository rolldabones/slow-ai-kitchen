"""Recompute the invented and illustrative figures that lean-ai.md gained at v0.4.0 (6 December 2026, KST).

Standard library only. No sources, no network, no model call. Rewrites evidence/flow-illustration.json
and exits 1 if any figure a page displays does not reproduce or is absent from its own subsection.
It covers five subsections of the module (Escapes and the relied-upon outcome; What the review caught; The owner as a queue;
The Owner's Ledger; Drawing work at the owner's rate) and the worked example of ledger-exercise.md.
The figures show arithmetic: the cost of escaped defects, queueing (Little, Kingman), a release rule
and one owner's ledger. They are not a measurement. First drafted on 1 December 2026 against the
proposal in proposals/; from v0.4.0 it checks the module, as oversight.py and amdahl.py do. From v0.7.0
it also covers What the review caught, and the ledger carries the defects caught before acceptance.
"""
import json
import re
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'evidence' / 'flow-illustration.json'
MODULE = ROOT.parent / 'lean-ai.md'
EXERCISE = ROOT / 'ledger-exercise.md'


def q(x, places='0.01'):
    return D(x).quantize(D(places), rounding=ROUND_HALF_UP)


def pct(x):
    return str(q(D(x) * 100, '0.1')) + '%'


def kingman_wait(rho, ca2, cs2, ts):
    """Kingman's approximation for one server: wait in queue, in the units of ts."""
    rho = D(rho)
    return rho / (1 - rho) * (D(ca2) + D(cs2)) / 2 * D(ts)


# 1. Escapes, on the module's month: 8 accepted, case-processing cost 446.00 (26.00 of it model and tools).
case_cost, model_cost, accepted = D('446.00'), D('26.00'), 8
escapes, cost_per_escape = 1, D('200.00')
per_accepted = case_cost / accepted
per_relied = (case_cost + escapes * cost_per_escape) / accepted
fivefold = (case_cost + 4 * model_cost) / accepted
escape_fig = {
    'accepted outcomes': str(accepted),
    'escapes found': str(escapes),
    'cost per escape': str(q(cost_per_escape)),
    'cost per accepted outcome': str(q(per_accepted)),
    'cost per relied-upon outcome': str(q(per_relied)),
    'rise over the accepted figure': pct(per_relied / per_accepted - 1),
    'rise from a fivefold model price': pct(fivefold / per_accepted - 1),
}

# 2. The owner as a queue: 10 reviews a day, so one review takes a tenth of a day.
CAP = D(10)
TS = 1 / CAP
queue_fig = {'reviews a day': str(CAP), 'planning ceiling': '0.8'}
for lam in ('8', '9', '9.5'):
    rho = D(lam) / CAP
    steady = kingman_wait(rho, 1, 1, TS)     # arrivals as variable as a random stream
    bursty = kingman_wait(rho, 4, 1, TS)     # drafts released in batches: ca^2 = 4
    queue_fig['load %s' % q(rho)] = str(q(rho))
    queue_fig['load %s: wait in days, random stream' % q(rho)] = str(q(steady))
    queue_fig['load %s: wait in days, batched' % q(rho)] = str(q(bursty))
    if lam != '8':
        queue_fig['load %s: items waiting when batched (Little)' % q(rho)] = str(q(D(lam) * bursty, '0.1'))
    ratio = bursty / steady
queue_fig['batched wait over random-stream wait'] = str(q(ratio, '0.1'))

# 3. The release rule: 30 drafts a day pushed at 10 reviews a day, or released behind a one-day buffer.
rope_fig = {
    'drafts a day': '30',
    'reviews a day': str(CAP),
    'pushed: unreviewed after a five-day week': str((30 - 10) * 5),
    'released at the owner\'s rate: most items ever waiting': str(int(CAP)),
}

# 4. The Owner's Ledger, on the same month (W16 categories of The owner's hours).
initial, correction, approval, standing_min, O = 100, 50, 30, 60, D('3.5')
detection = initial + correction
Dh = D(detection + approval + standing_min) / 60
ledger_fig = {
    'initial review, minutes': str(initial),
    'correction and re-review, minutes': str(correction),
    'detection, minutes': str(detection),
    'acceptance, minutes': str(approval),
    'standing review, hours': str(q(D(standing_min) / 60, '0.1')),
    'D, hours': str(q(Dh, '0.1')),
    'O, hours': str(O),
    'attempted': '10',
    'accepted': str(accepted),
    'cost per accepted outcome': str(q(per_accepted)),
    'cost per relied-upon outcome': str(q(per_relied)),
    'oversight load': str(q(Dh / O)),
    'planning ceiling': '0.8',
    'share of review minutes that was detection': pct(D(detection) / (detection + approval)),
}

# 4a. What the review caught, on the same month: 3 material defects before acceptance, 1 escape after it.
caught = 3
ledger_fig['material defects caught before acceptance'] = str(caught)
ledger_fig['material defects known, caught and escaped'] = str(caught + escapes)
caught_fig = {
    'material defects caught before acceptance': str(caught),
    'escapes found': str(escapes),
    'detection, minutes': str(detection),
    'detection, priced': str(q(detection * D('1.40'))),
    'cost per escape': str(q(cost_per_escape)),
    'the caught defects at the price of an escape': str(q(caught * cost_per_escape)),
}

# 5. The exercise: a second invented month, hours unless marked.
notes, by_hand_min, prep_min = 240, 30, 5
det_min, acc_min, exc_share, exc_min, upkeep = 6, 2, D('0.10'), 20, 4
esc, esc_hours, O2, notes2 = 5, 2, 22, 360
def month(n):
    det = D(n * det_min) / 60
    acc = D(n * acc_min) / 60
    exc = D(n) * exc_share * exc_min / 60
    return det, acc, exc
before_h = D(notes * by_hand_min) / 60
gross = D(notes * (by_hand_min - prep_min)) / 60
det, acc, exc = month(notes)
added = det + acc + exc + upkeep
net = gross - added
owner = acc + exc + upkeep
det2, acc2, exc2 = month(notes2)
owner2 = acc2 + exc2 + upkeep
exercise_fig = {
    'notes a month': str(notes),
    'hours by hand': str(q(before_h, '1')),
    'gross hours removed': str(q(gross, '1')),
    'detection review added': str(q(det, '1')),
    'acceptance added': str(q(acc, '1')),
    'exceptions added': str(q(exc, '1')),
    'upkeep added': str(upkeep),
    'oversight hours added': str(q(added, '1')),
    'net capacity': str(q(net, '1')),
    'escapes': str(esc),
    'hours to correct the escapes': str(esc * esc_hours),
    'net capacity after escapes': str(q(net - esc * esc_hours, '1')),
    'owner: hours demanded': str(q(owner, '1')),
    'owner: qualified hours': str(O2),
    'owner: load': str(q(owner / O2)),
    'at 360 notes: hours demanded of the owner': str(q(owner2, '1')),
    'at 360 notes: load': str(q(owner2 / O2)),
    'at 360 notes: governed share': pct(D(O2) / owner2),
}


def section(text, heading, level='### '):
    start = text.find(heading)
    if start < 0:
        return ''
    end = text.find('\n' + level, start + len(heading))
    nxt = text.find('\n## ', start + len(heading))
    ends = [e for e in (end, nxt) if e > start]
    return text[start:min(ends)] if ends else text[start:]


def absent(figs, body):
    return sorted({v for v in figs.values()
                   if not re.search(r'(?<![\d.])' + re.escape(v) + r'(?![\d])', body)})


module = MODULE.read_text(encoding='utf-8')
exercise = EXERCISE.read_text(encoding='utf-8') if EXERCISE.exists() else ''
checks = [
    ('lean-ai.md, Escapes and the relied-upon outcome', escape_fig, section(module, '### Escapes and the relied-upon outcome')),
    ('lean-ai.md, What the review caught', caught_fig, section(module, '### What the review caught')),
    ('lean-ai.md, The owner as a queue', queue_fig, section(module, '### The owner as a queue')),
    ('lean-ai.md, The Owner\'s Ledger', ledger_fig, section(module, '### The Owner\'s Ledger')),
    ('lean-ai.md, Drawing work at the owner\'s rate', rope_fig, section(module, '### Drawing work at the owner\'s rate')),
    ('ledger-exercise.md, The worked example', exercise_fig, section(exercise, '## The worked example', '## ')),
]
missing = {}
for name, figs, body in checks:
    if not body:
        missing[name] = ['the section was not found']
    else:
        a = absent(figs, body)
        if a:
            missing[name] = a
result = {
    'date': '2026-12-06 (KST)',
    'status': 'invented and illustrative figures; arithmetic only; not a measurement',
    'amended': '2026-12-30 (KST)',
    'source': 'lean-ai.md v0.4.0, amended at v0.7.0, and lean-ai/ledger-exercise.md',
    'formulas': {
        'cost per relied-upon outcome': '(case-processing cost + escapes x cost per escape) / outcomes accepted',
        'wait (Kingman)': 'rho / (1 - rho) x (ca^2 + cs^2) / 2 x review time; ca^2 = 1 random stream, 4 batched; cs^2 = 1',
        'items waiting (Little)': 'arrival rate x wait',
        'oversight load': 'D / O',
    },
    'figures': {name: figs for name, figs, _ in checks},
    'displayed figures absent from their section': missing,
}
OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2, ensure_ascii=False))
sys.exit(1 if missing else 0)
