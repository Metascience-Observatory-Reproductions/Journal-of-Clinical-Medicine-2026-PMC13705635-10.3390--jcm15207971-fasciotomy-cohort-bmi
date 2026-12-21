"""Consistency checks on Table S1 of Pan et al. 2026 (J. Clin. Med. 15:7971) that need no
generator code from this repository except where stated: the paper's Table 1, Table 2 and
regression results recomputed from the deposited sheet, the constants of the BMI and time
recipes, and the columns not reproduced.

Quartiles are computed two ways: NumPy's default linear interpolation (also pandas' and Excel's
QUARTILE.INC) and SPSS's default "weighted average" definition (NumPy method 'weibull').
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'de_identified_dataset.csv', encoding='utf-8')))
hdr = list(rows[0])[1:]


def col(name, group=None):
    v = [r[name] for r in rows if group is None or r['Group (1=SDT, 2=SG)'] == str(group)]
    return np.array([np.nan if x == '' else float(x) for x in v])


G = 'Group (1=SDT, 2=SG)'
n_obs = 0


def obs(text):
    global n_obs
    n_obs += 1
    print(f'\n{n_obs}. {text}')


def msd(x):
    return f'{x.mean():.2f} ± {x.std(ddof=1):.2f}'


def med(x):
    q1, q3 = np.percentile(x, [25, 75], method='linear')
    w1, w3 = np.percentile(x, [25, 75], method='weibull')
    return f'{np.median(x):.10g} ({q1:.10g}, {q3:.10g}; SPSS weighted average {w1:.10g}, {w3:.10g})'


def count(name, g, code=1):
    x = col(name, g)
    return int((x == code).sum()), len(x)


# ---- 1. Table 1 -------------------------------------------------------------------------
obs('Table 1 recomputed from the sheet (published value in brackets). Quartiles: linear '
    'interpolation first, then SPSS weighted average.')
age1, age2 = col('Age (years)', 1), col('Age (years)', 2)
print(f'   Age SDT {msd(age1)} [44.39 ± 15.35], SG {msd(age2)} [41.69 ± 14.32], '
      f't-test p = {stats.ttest_ind(age1, age2).pvalue:.3f} [0.461]')
for name, lab, pub in [('Sex (1=male, 2=female)', 'Sex male', '17 (54.8%) | 15 (41.7%), p 0.406'),
                       ('Smoking (1=yes, 2=no)', 'Smoking', '17 (54.8%) | 15 (41.7%), p 0.406'),
                       ('Open fracture (1=yes, 2=no)', 'Open fracture', '8 (25.8%) | 10 (27.8%), p 1.000')]:
    a, na = count(name, 1)
    b, nb = count(name, 2)
    tab = [[a, na - a], [b, nb - b]]
    pc = stats.chi2_contingency(tab, correction=True)[1]
    pf = stats.fisher_exact(tab)[1]
    print(f'   {lab}: SDT {a}/{na}, SG {b}/{nb}; chi-square (Yates) p = {pc:.3f}, '
          f'Fisher p = {pf:.3f} [{pub}]')
for name, pub in [('Wound length (cm)', '22.0 (20.0, 23.5) | 22.0 (20.0, 24.25), p 0.462')]:
    x1, x2 = col(name, 1), col(name, 2)
    p = stats.mannwhitneyu(x1, x2, alternative='two-sided').pvalue
    print(f'   {name}: SDT {med(x1)}, SG {med(x2)}, Mann-Whitney p = {p:.3f} [{pub}]')
x1, x2 = col('Wound width (cm)', 1), col('Wound width (cm)', 2)
print(f'   Wound width SDT {msd(x1)} [7.23 ± 1.71], SG {msd(x2)} [7.31 ± 1.53], '
      f't-test p = {stats.ttest_ind(x1, x2).pvalue:.3f} [0.841]')
t1, t2 = col('Time from injury to fasciotomy (h)', 1), col('Time from injury to fasciotomy (h)', 2)
print(f'   Time from injury to fasciotomy SDT {med(t1)} [4.5 (3.5, 5.2)], SG {med(t2)} [5.7 (4.3, 6.5)], '
      f'Mann-Whitney p = {stats.mannwhitneyu(t1, t2, alternative="two-sided").pvalue:.3f} [0.012]')
b1, b2 = col('BMI (kg/m2)', 1), col('BMI (kg/m2)', 2)
print(f'   BMI SDT {msd(b1)} [23.85 ± 2.88], SG {msd(b2)} [24.20 ± 3.20], '
      f't-test p = {stats.ttest_ind(b1, b2).pvalue:.3f} [0.638]')
age = col('Age (years)')
sex = col('Sex (1=male, 2=female)')
print(f'   Whole cohort: age {msd(age)}, range {age.min():g}-{age.max():g} '
      f'["mean age of 42.94 ± 14.76 years (range, 16–74 years)"]; '
      f'{int((sex == 1).sum())} males, {int((sex == 2).sum())} females ["32 males and 35 females"]')

# ---- 2. Table 2 -------------------------------------------------------------------------
obs('Table 2 recomputed from the sheet (published value in brackets). Quartiles as in 1.')
for name, pub in [('Number of operations', '1.0 (1.0, 1.0) | 2.0 (2.0, 2.0)'),
                  ('Wound healing time (days)', '14.0 (12.0, 15.0) | 18.5 (17.0, 20.0)'),
                  ('Hospital stay (days)', '27.0 (22.5, 32.5) | 46.0 (42.75, 58.5)'),
                  ('Wound-closure-related costs (CNY)', '1656.0 (1656.0, 1656.0) | 14,926.5 (11,971.5, 16,631.25)')]:
    x1, x2 = col(name, 1), col(name, 2)
    d = np.subtract.outer(x2, x1).ravel()
    print(f'   {name}: SDT {med(x1)}, SG {med(x2)}; Hodges-Lehmann SG - SDT = {np.median(d):g} '
          f'[{pub}]')
x = col('Number of suture tightening sessions', 1)
print(f'   Number of suture tightening sessions: SDT {med(x)} [3.0 (3.0, 3.5)]')

# ---- 3. Adjusted regression --------------------------------------------------------------
obs('Adjusted healing-time ratio (log wound healing time on group, time to fasciotomy and '
    'wound width; then also age). Paper: 1.412 (95% CI 1.303 to 1.531) and 1.420 (1.311 to 1.539).')
y = np.log(col('Wound healing time (days)'))
grp = (col(G) == 2).astype(float)
for covs, lab in [(['Time from injury to fasciotomy (h)', 'Wound width (cm)'], 'group + time + width'),
                  (['Time from injury to fasciotomy (h)', 'Wound width (cm)', 'Age (years)'], '+ age')]:
    X = np.column_stack([np.ones(len(y)), grp] + [col(c) for c in covs])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = len(y) - X.shape[1]
    se = np.sqrt(np.diag(resid @ resid / dof * np.linalg.inv(X.T @ X)))
    tq = stats.t.ppf(0.975, dof)
    print(f'   {lab}: ratio {np.exp(beta[1]):.3f} (95% CI {np.exp(beta[1] - tq * se[1]):.3f} to '
          f'{np.exp(beta[1] + tq * se[1]):.3f})')

# ---- 4. BMI recipe constants -------------------------------------------------------------
# The standard-normal draws below are the plain NumPy legacy stream, also used by replay.py.
z = np.random.RandomState(12345).standard_normal(469)
z_sdt, z_sg = z[268:299], z[299:335]


def standardise(w):
    return (w - w.mean()) / w.std(ddof=1)


obs('BMI recipe: draws standardised to sample mean 0 and SD 1, then scaled to a target mean and '
    'SD. Grid of targets (step 0.001) that reproduce every cell at 2 decimals:')
for lab, w, y, clip in [('SDT', z_sdt, b1, True), ('SG', z_sg, b2, False)]:
    ok = []
    for m in np.arange(23.50, 24.50, 0.001):
        for s in np.arange(2.80, 3.40, 0.001):
            g = np.round(np.clip(m + s * standardise(w), 17, None), 2)
            if np.all(np.abs(g - y) < 1e-9):
                ok.append((m, s))
    ok = np.array(ok)
    print(f'   {lab}: {len(ok)} grid point(s); mean {ok[:, 0].min():.3f} to {ok[:, 0].max():.3f}, '
          f'SD {ok[:, 1].min():.3f} to {ok[:, 1].max():.3f}')
g_sdt = 23.80 + 3.00 * standardise(z_sdt)
print(f'   SDT before setting values below 17 to 17: mean {g_sdt.mean():.2f}, SD {g_sdt.std(ddof=1):.2f}; '
      f'values below 17: {np.round(g_sdt[g_sdt < 17], 2).tolist()} at sheet rows '
      f'{[4 + int(i) for i in np.where(g_sdt < 17)[0]]}; published there: '
      f'{[float(b1[i]) for i in np.where(g_sdt < 17)[0]]}')
print(f'   SDT as published (after that step): {msd(b1)}, which is Table 1 (23.85 ± 2.88). '
      f'SG target 24.20 ± 3.20 is Table 1 for SG; sheet SG: {msd(b2)}.')
for lab, w, y in [('SDT', z_sdt, b1), ('SG', z_sg, b2)]:
    best = 0
    for m in np.arange(22.0, 26.0, 0.01):
        for s in np.arange(2.5, 3.5, 0.01):
            best = max(best, int(np.sum(np.abs(np.round(np.clip(m + s * w, 17, None), 2) - y) < 1e-9)))
    print(f'   {lab}: without the standardising step (plain normal(m, s), m and s on a 0.01 grid) '
          f'at most {best} of {len(y)} cells reproduce')

# ---- 5. Time recipe constants ------------------------------------------------------------
obs('Time from injury to fasciotomy: round(median * exp(sigma * z), 1), i.e. '
    'np.random.lognormal(log(median), sigma). Grid (median step 0.01, sigma step 0.001) of '
    'constants that reproduce every cell:')
for lab, w, y in [('SDT', z[402:433], t1), ('SG', z[433:469], t2)]:
    ok = [(m, s) for m in np.arange(4.0, 6.0, 0.01) for s in np.arange(0.2, 0.4, 0.001)
          if np.all(np.abs(np.round(m * np.exp(s * w), 1) - y) < 1e-9)]
    ok = np.array(ok)
    print(f'   {lab}: {len(ok)} grid point(s); median {ok[:, 0].min():.2f} to {ok[:, 0].max():.2f}, '
          f'sigma {ok[:, 1].min():.3f} to {ok[:, 1].max():.3f}')
print(f'   Sheet medians: SDT {np.median(t1):g}, SG {np.median(t2):g} (Table 1: 4.5 and 5.7)')

# ---- 6. Columns not reproduced -----------------------------------------------------------
obs('Other columns against the unused draws 0-267 and 335-401 (each group block, every start '
    'position in those windows): largest |correlation| between the column and the draws.')
zz = np.random.RandomState(12345).standard_normal(469)
starts = list(range(0, 268 - 30)) + list(range(335, 402 - 30))
for name in hdr[2:]:
    if name in ('BMI (kg/m2)', 'Time from injury to fasciotomy (h)', G):
        continue
    best = []
    for g in (1, 2):
        x = col(name, g)
        if np.isnan(x).any() or x.std() == 0:
            continue
        cs = [abs(np.corrcoef(x, zz[s:s + len(x)])[0, 1]) for s in starts if s + len(x) <= 469]
        best.append(f'{"SDT" if g == 1 else "SG"} {max(cs):.2f}')
    print(f'   {name}: {", ".join(best)}')
own = [np.corrcoef(b1, zz[268:299])[0, 1], np.corrcoef(b2, zz[299:335])[0, 1],
       np.corrcoef(np.log(t1), zz[402:433])[0, 1], np.corrcoef(np.log(t2), zz[433:469])[0, 1]]
print(f'   For comparison, BMI SDT/SG and log(time) SDT/SG against their own draws: '
      f'{", ".join(f"{c:.4f}" for c in own)}')

obs('Row order within each group: age is in ascending order except for a few rows; '
    'BMI and time follow the draw order in the current row order.')
for g, lab, start in [(1, 'SDT', 4), (2, 'SG', 35)]:
    a = col('Age (years)', g)
    breaks = [start + i + 1 for i in range(len(a) - 1) if a[i + 1] < a[i]]
    print(f'   {lab}: age decreases at sheet rows {breaks}')
obs('Quartile definition: the published quartiles of Tables 1 and 2 against NumPy linear '
    'interpolation (pandas default, Excel QUARTILE.INC) and SPSS weighted average, at the '
    'printed decimals.')
PUBQ = [('Wound length (cm)', 1, 20.0, 23.5, 1), ('Wound length (cm)', 2, 20.0, 24.25, 2),
        ('Time from injury to fasciotomy (h)', 1, 3.5, 5.2, 1),
        ('Time from injury to fasciotomy (h)', 2, 4.3, 6.5, 1),
        ('Number of operations', 1, 1.0, 1.0, 1), ('Number of operations', 2, 2.0, 2.0, 1),
        ('Number of suture tightening sessions', 1, 3.0, 3.5, 1),
        ('Wound healing time (days)', 1, 12.0, 15.0, 1), ('Wound healing time (days)', 2, 17.0, 20.0, 1),
        ('Hospital stay (days)', 1, 22.5, 32.5, 1), ('Hospital stay (days)', 2, 42.75, 58.5, 2),
        ('Wound-closure-related costs (CNY)', 1, 1656.0, 1656.0, 1),
        ('Wound-closure-related costs (CNY)', 2, 11971.5, 16631.25, 2)]
for method in ('linear', 'weibull'):
    agree, total, differ = 0, 0, []
    for name, g, q1p, q3p, dec in PUBQ:
        x = col(name, g)
        x = x[~np.isnan(x)]
        for q, pub in zip(np.percentile(x, [25, 75], method=method), (q1p, q3p)):
            total += 1
            if abs(q - pub) <= 0.5 * 10 ** -dec + 1e-9:
                agree += 1
            else:
                differ.append(f'{name.split(" (")[0]} {"SDT" if g == 1 else "SG"} {q:.10g} (published {pub:.10g})')
    print(f'   {method}: {agree} of {total} published quartiles agree'
          + (f'; differ: {"; ".join(differ)}' if differ else ''))
print(f'\n{n_obs} observations.')
