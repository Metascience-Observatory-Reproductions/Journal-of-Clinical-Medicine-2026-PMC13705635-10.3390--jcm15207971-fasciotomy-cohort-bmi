"""Regenerate the BMI and time-to-fasciotomy columns of Table S1 ("De-identified dataset")
of Pan et al. 2026, J. Clin. Med. 15(20):7971, from NumPy's legacy generator seeded with 12345,
and compare every cell with the published value.

Reads de_identified_dataset.csv (a transcription of the sheet), writes compare.csv
(published, generated, diff for each of the 134 cells) and exits non-zero unless every cell is
reproduced at its printed precision (BMI 2 decimals, time 1 decimal).

Only NumPy is needed. NumPy's legacy RandomState stream (np.random.seed / np.random.normal)
has not changed between NumPy versions.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N_SDT, N_SG = 31, 36

# ---- the generating recipe: one seed, draws taken in this order --------------------------
np.random.seed(12345)
unused_0_267 = np.random.normal(size=268)        # draws 0-267: not found in the sheet

z = np.random.normal(size=N_SDT)                  # draws 268-298: BMI, SDT group
bmi_sdt = 23.80 + 3.00 * (z - z.mean()) / z.std(ddof=1)
bmi_sdt = np.clip(bmi_sdt, 17, None)              # values below 17 are set to 17

z = np.random.normal(size=N_SG)                   # draws 299-334: BMI, SG group
bmi_sg = 24.20 + 3.20 * (z - z.mean()) / z.std(ddof=1)
bmi_sg = np.clip(bmi_sg, 17, None)                # no SG value is below 17

unused_335_401 = np.random.normal(size=67)        # draws 335-401: not found in the sheet

time_sdt = np.random.lognormal(mean=np.log(4.5), sigma=0.30, size=N_SDT)   # draws 402-432
time_sg = np.random.lognormal(mean=np.log(5.5), sigma=0.32, size=N_SG)     # draws 433-468

GEN = {
    'BMI (kg/m2)': (np.concatenate([bmi_sdt, bmi_sg]), 2,
                    list(range(268, 299)) + list(range(299, 335))),
    'Time from injury to fasciotomy (h)': (np.concatenate([time_sdt, time_sg]), 1,
                                           list(range(402, 433)) + list(range(433, 469))),
}
SHORT = {'BMI (kg/m2)': 'BMI', 'Time from injury to fasciotomy (h)': 'time_h'}

# ---- compare with the published sheet -----------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'de_identified_dataset.csv', encoding='utf-8')))
assert len(rows) == N_SDT + N_SG
assert [r['Group (1=SDT, 2=SG)'] for r in rows] == ['1'] * N_SDT + ['2'] * N_SG

out = []
tally = {c: [0, 0] for c in GEN}
for i, r in enumerate(rows):
    rec = {'sheet_row': r['sheet_row'], 'Patient_ID': r['Patient_ID'],
           'group': 'SDT' if r['Group (1=SDT, 2=SG)'] == '1' else 'SG'}
    for col, (gen, dec, pos) in GEN.items():
        s = SHORT[col]
        pub = float(r[col])
        g = float(gen[i])
        d = pub - g
        ok = abs(d) <= 0.5 * 10 ** -dec + 1e-9
        tally[col][0] += ok
        tally[col][1] += 1
        rec[f'{s}_draw'] = pos[i]
        rec[f'{s}_published'] = r[col]
        rec[f'{s}_generated'] = repr(g)
        rec[f'{s}_diff'] = '0' if d == 0 else f'{d:.2e}'
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

ok = n = 0
for col, (k, m) in tally.items():
    print(f'{col}: {k} of {m} cells reproduced (SDT rows 4-34, SG rows 35-70)')
    ok += k
    n += m
print(f'{ok} of {n} cells reproduced by np.random.seed(12345) draws 268-334 and 402-468.')
sys.exit(0 if ok == n else 1)
