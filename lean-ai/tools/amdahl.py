"""Recompute the illustrative figures of lean-ai.md section 5, When review is the bottleneck (v0.3.0, 29 November 2026, KST).

Standard library only. No sources, no network, no model call. Rewrites evidence/amdahl-illustration.json
and exits 1 if any figure the module displays does not reproduce or is absent from the subsection. The
figures are illustrative: they show the arithmetic of Amdahl's Law applied to review. They are not a
measurement.
"""
import json
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'evidence' / 'amdahl-illustration.json'


def r(x, places='0.01'):
    return D(x).quantize(D(places), rounding=ROUND_HALF_UP)


def speedup(review, total, s):
    """Amdahl: the review minutes are not sped up; the rest is sped up by s."""
    return D(total) / (D(review) + (D(total) - D(review)) / D(s))


TOTAL, S = 100, 10          # minutes per item by hand; AI produces ten times faster (illustrative)
drafts, reviews, days = 30, 10, 5   # items drafted and reviewed per day; a five-day week (illustrative)

figures = {
    'r at 20 minutes of review': str(r(D(20) / TOTAL * 100, '1')) + '%',
    'minutes per item, 20 of review, 10x': str(r(D(20) + D(80) / S, '1')),
    'speedup, 20 of review, 10x': str(r(speedup(20, TOTAL, S))) + 'x',
    'ceiling, 20 of review': str(r(D(TOTAL) / 20, '1')) + 'x',
    'speedup, 40 of review, 10x': str(r(speedup(40, TOTAL, S))) + 'x',
    'ceiling, 40 of review': str(r(D(TOTAL) / 40, '0.1')) + 'x',
    'unreviewed per day': drafts - reviews,
    'unreviewed after the week': (drafts - reviews) * days,
    'minutes per item, review halved to 10, 10x': str(r(D(10) + D(80) / S, '1')),
    'speedup, review halved to 10, 10x': str(r(D(TOTAL) / (D(10) + D(80) / S))) + 'x',  # same 80 minutes of production, against the same 100 by hand
}
displayed = {  # as printed in lean-ai.md v0.3.0
    'r at 20 minutes of review': '20%',
    'minutes per item, 20 of review, 10x': '28',
    'speedup, 20 of review, 10x': '3.57x',
    'ceiling, 20 of review': '5x',
    'speedup, 40 of review, 10x': '2.17x',
    'ceiling, 40 of review': '2.5x',
    'unreviewed per day': 20,
    'unreviewed after the week': 100,
    'minutes per item, review halved to 10, 10x': '18',
    'speedup, review halved to 10, 10x': '5.56x',
}
mismatch = {k: (figures[k], displayed[k]) for k in displayed if figures[k] != displayed[k]}
module = ROOT.parent / 'lean-ai.md'
text = module.read_text(encoding='utf-8')
start = text.find('### When review is the bottleneck')
end = text.find('### ', start + 4)
section = text[start:end] if start >= 0 and end > start else ''
import re
absent = sorted({str(v) for v in displayed.values()
                 if not re.search(r'(?<![\d.])' + re.escape(str(v)) + r'(?![\d])', section)})
if not section:
    absent = ['the subsection When review is the bottleneck was not found in lean-ai.md']
result = {
    'date': '2026-11-29 (KST)',
    'status': 'illustrative figures; arithmetic only; not a measurement',
    'source': 'lean-ai.md v0.3.0, section 5, When review is the bottleneck',
    'formula': 'speedup = 1 / (r + (1 - r) / s); ceiling = 1 / r',
    'inputs': {'minutes per item by hand': TOTAL, 'production speedup s': S,
               'drafts per day': drafts, 'reviews per day': reviews, 'days': days},
    'figures': figures,
    'all displayed figures reproduce': not mismatch,
    'mismatches': mismatch,
    'displayed figures absent from the module': absent,
}
OUT.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))
sys.exit(1 if mismatch or absent else 0)
