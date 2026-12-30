"""Recompute the figures of the panda's week, the one worked example the book carries through its chapters.

Standard library only. No sources, no network, no model call. The week is the founder's row of Table 5 of
The Boundary and the Limit (36 proposals, 12 minutes to read each, one in four needing 20 minutes of
correction, one standing hour, ten hours to give). The prices, the escape and the steps are invented here.
Run with no argument it prints every figure. Run with a folder of chapters it also checks that each figure
a chapter is listed for is displayed there, and exits 1 if one is absent. It is arithmetic, not a measurement.
"""
import json
import re
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path


def q(x, places='0.01'):
    return D(x).quantize(D(places), rounding=ROUND_HALF_UP)


def pct(x, places='0.1'):
    return str(q(D(x) * 100, places)) + '%'


RATE = D('1.40')        # price of a minute, as in the module's illustration
DRAFT = D('2.00')       # model and tool charge per attempt, as in the module's illustration
O, S = D(10), D(1)      # the panda's qualified hours; the standing hour
A, T = D(12), D(20)     # minutes to read a proposal; minutes to correct one that needs it


def hours(n, a, e, t, s):
    return D(n) * (D(a) + D(e) * D(t)) / 60 + D(s)


def capacity(o, a, e, t, s):
    """Items the owner can take in the period. Standing hours come off first."""
    return (D(o) - D(s)) * 60 / (D(a) + D(e) * D(t))


def reviews_ahead(d, o=O, s=S):
    """Reviews ahead of a new item, one owner, arrivals and reviews as variable as a random stream.
    The standing hours come off both sides first: they are not served from the queue."""
    rho = (D(d) - D(s)) / (D(o) - D(s))
    return rho / (1 - rho)


f = {}

# The week as it starts, then after a better brief and a price check, then after eight are declined.
d0 = hours(36, A, '0.25', T, S)
d1 = hours(36, A, '0.125', T, S)
d2 = hours(28, A, '0.125', T, S)
d_floor = hours(36, A, 0, T, S)
f['week'] = {
    'hours demanded at the start': str(q(d0, '0.1')), 'load at the start': str(q(d0 / O)),
    'hours after the brief and the check': str(q(d1, '0.1')), 'load after the brief and the check': str(q(d1 / O)),
    'hours after eight are declined': str(q(d2, '0.1')), 'load after eight are declined': str(q(d2 / O)),
    'hours with no corrections at all': str(q(d_floor, '0.1')), 'load with no corrections at all': str(q(d_floor / O)),
    'minutes of correction at the start': str(q(D(36) * D('0.25') * T, '1')),
    'minutes of reading': str(q(D(36) * A, '1')),
    'reading hours after the brief and the check': str(q(d1 - S, '0.1')),
    'reviews ahead after the brief and the check': str(q(reviews_ahead(d1), '1')),
    'reviews ahead at a load of 0.80': str(q(reviews_ahead(O * D('0.8')), '0.1')),
    'reviews ahead after eight are declined': str(q(reviews_ahead(d2), '1')),
}
# A second standing hour, to keep the panda able to judge.
d3 = hours(28, A, '0.125', T, S + 1)
k3 = int(capacity(O * D('0.8'), A, '0.125', T, S + 1))
f['competence'] = {
    'hours at 28 with a second standing hour': str(q(d3, '0.1')), 'load at 28 with a second standing hour': str(q(d3 / O)),
    'K at the ceiling with a second standing hour': str(k3),
}
f['capacity'] = {
    # whole proposals: a part of one cannot be accepted
    'K at the start': str(int(capacity(O, A, '0.25', T, S))),
    'K at the ceiling of 0.8': str(int(capacity(O * D('0.8'), A, '0.25', T, S))),
    'K after the brief and the check': str(int(capacity(O, A, '0.125', T, S))),
    'K after, at the ceiling': str(int(capacity(O * D('0.8'), A, '0.125', T, S))),
    'K if standing hours are forgotten': str(int(O * 60 / (A + D('0.25') * T))),
}

# What one accepted proposal costs in the first week: 36 drafts, 9 of them drafted twice.
attempts = 36 + 9
model = attempts * DRAFT
oversight = d0 * 60 * RATE
total = model + oversight
per = total / 36
esc = D(6) * 60 * RATE
f['cost'] = {
    'attempts': str(attempts), 'model and tool charges': str(q(model)), 'oversight, priced': str(q(oversight)),
    'total': '{:,}'.format(q(total)), 'per accepted proposal': str(q(per)), 'oversight share': pct(oversight / total),
    'per accepted proposal at five times the model price': str(q((total + 4 * model) / 36)),
    'rise at five times the model price': pct((total + 4 * model) / total - 1),
    'cost of one escape, six hours': str(q(esc)),
    'per relied-upon proposal, one escape': str(q((total + esc) / 36)),
    'rise from one escape': pct((total + esc) / total - 1),
}

# An audit of a sample: the count has to be scaled to the cohort, and none found is not none.
found, sampled, accepted = 1, 12, 36
scaled = D(found) * accepted / sampled
f['audit'] = {
    'found in the sample': str(found), 'sampled': str(sampled), 'scaled to the week': str(q(scaled, '1')),
    'per relied-upon proposal, unscaled': str(q((total + found * esc) / 36)),
    'per relied-upon proposal, scaled': str(q((total + scaled * esc) / 36)),
    'none found in 12: rate still possible at 95%': pct(1 - 0.05 ** (1 / 12), '1'),
    'none found in 36: rate still possible at 95%': pct(1 - 0.05 ** (1 / 36), '1'),
    'none found in 59: rate still possible at 95%': pct(1 - 0.05 ** (1 / 59), '1'),
}
# The module's own month (446.00, 8 accepted, 200.00 an escape), audited by a sample of 4 that finds 1.
f['module month'] = {
    'audit of all 8, 1 found': str(q((D(446) + 200) / 8)),
    'audit of 4, 1 found, unscaled': str(q((D(446) + 200) / 8)),
    'audit of 4, 1 found, scaled': str(q((D(446) + 2 * 200) / 8)),
}

# Five steps in a row, each right 95 times in 100; then the same with a check that catches four errors in five.
p = D('0.95')
pc = 1 - (1 - p) * D('0.2')
f['line'] = {
    'one step': pct(p, '1'), 'five steps': pct(p ** 5, '1'),
    'ten steps': pct(p ** 10, '1'),
    'one step with a check': pct(pc, '1'), 'five steps, each checked': pct(pc ** 5, '1'),
}

# Amdahl on one proposal: 80 minutes to write by hand and 20 to review, as in the module.
def speed(r, s):
    return 1 / (D(r) + (1 - D(r)) / D(s))
f['amdahl'] = {'twenty percent review, ten times faster': str(q(speed('0.2', 10))),
               'ceiling': str(q(1 / D('0.2'), '1'))}

# The rope moves the queue. Thirty requests a day, ten reviews a day, five days.
req, rev, days, buf = 30, 10, 5, 10
f['rope'] = {
    'requests in the week': str(req * days), 'accepted either way': str(rev * days),
    'pushed: drafts waiting for the owner': str((req - rev) * days),
    'drawn: drafts waiting for the owner, at most': str(buf),
    'drawn: requests not yet started': str(req * days - rev * days - buf),
}

# The other two owners of the same firm (the paper's Table 5).
f['firm'] = {
    'operations lead, load': str(q(hours(600, '0.5', '0.02', 15, 1) / 10)),
    'service lead, load': str(q(hours(1500, '0.1', '0.03', 6, 1) / 10)),
    'service lead at twice the volume, hours': str(q(hours(3000, '0.1', '0.03', 6, 1), '0.1')),
    'firm, hours demanded': str(q(d0 + hours(600, '0.5', '0.02', 15, 1) + hours(1500, '0.1', '0.03', 6, 1), '0.1')),
}

# The model update of Chapter 7, on the week as Chapter 4 left it: 28 proposals, the share needing correction doubled.
f['update'] = {'panda, hours in the update week after Chapter 4': str(q(hours(28, A, '0.25', T, S), '0.1')),
               'panda, hours in the update week as the paper has it': str(q(hours(36, A, '0.5', T, S), '0.1'))}

# Which figures each chapter displays. The key is the start of the chapter's file name.
SHOWN = {
    '02': [('cost', None), ('audit', None)],
    '03': [('line', ['five steps', 'ten steps', 'five steps, each checked']), ('amdahl', None)],
    '04': [('week', ['hours demanded at the start', 'load at the start', 'hours after the brief and the check',
                     'load after the brief and the check', 'hours after eight are declined',
                     'load after eight are declined', 'load with no corrections at all',
                     'reading hours after the brief and the check', 'reviews ahead after the brief and the check',
                     'reviews ahead at a load of 0.80', 'reviews ahead after eight are declined']),
           ('capacity', ['K at the start', 'K at the ceiling of 0.8', 'K after, at the ceiling']),
           ('competence', None)],
    '05': [('rope', None)],
    '07': [('update', None)],
}


def main():
    print(json.dumps(f, indent=1))
    if len(sys.argv) < 2:
        return 0
    bad = 0
    for path in sorted(Path(sys.argv[1]).glob('[01][0-9]-*.md')):
        body = path.read_text(encoding='utf-8')
        for group, keys in SHOWN.get(path.name[:2], []):
            for k in keys or f[group]:
                v = f[group][k]
                if not re.search(r'(?<![\d.])' + re.escape(v).replace('%', '(%| percent)') + r'(?![\d])', body):
                    print('ABSENT', path.name, group, '|', k, '|', v)
                    bad += 1
    print('figures absent:', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
