# Reproducing data in "Clinical Application of Suture Distraction Technique for Closure of Decompression Incisions Following Lower-Leg Compartment Syndrome: A Retrospective Cohort Study" with a random number generator

**Summary**

- All 134 cells of two per-patient columns in the paper's de-identified dataset (Table S1, sheet
  `De-identified dataset`) equal the output of NumPy's legacy generator seeded with 12345:
  `BMI (kg/m2)` (67 cells, column H) and `Time from injury to fasciotomy (h)` (67 cells,
  column G).
- One program, drawing in order from the seed, makes both columns: BMI from draws 268-334
  (standard normal draws rescaled to a mean and SD of 23.80 and 3.00 for the SDT group, with values
  below 17 set to 17, and 24.20 and 3.20 for the SG group), and time from draws 402-468
  (`np.random.lognormal` with medians 4.5 h and 5.5 h).
- The paper presents the sheet as "The de-identified dataset supporting the findings of this
  study" for a retrospective cohort of 67 patients; it does not say any values were generated.
- The paper's Table 1 BMI and time rows (23.85 ± 2.88 and 24.20 ± 3.20; 4.5 (3.5, 5.2) and
  5.7 (4.3, 6.5), p = 0.012) and its adjusted healing-time ratios (1.412 and 1.420), whose model
  includes time from injury to fasciotomy, are all recomputed exactly from the deposited sheet.

## Paper

Yuan Pan, Tao Wang, Min An, Yingying Deng, Chao Feng. "Clinical Application of Suture Distraction
Technique for Closure of Decompression Incisions Following Lower-Leg Compartment Syndrome: A
Retrospective Cohort Study". *Journal of Clinical Medicine* 2026, 15(20), 7971.
DOI: [10.3390/jcm15207971](https://doi.org/10.3390/jcm15207971).
Europe PMC: [PMC13705635](https://europepmc.org/article/PMC/PMC13705635).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the paper's Supplementary Material (Table S1) from
   <https://www.mdpi.com/article/10.3390/jcm15207971/s1>; the file is
   `jcm-4524462-supplementary.xlsx`. Open sheet `De-identified dataset`. The SDT group is rows
   4-34 and the SG group rows 35-70; the reproduced cells are G4:G70
   (`Time from injury to fasciotomy (h)`) and H4:H70 (`BMI (kg/m2)`). `de_identified_dataset.csv`
   in this repository is a transcription of the whole sheet (all 15 columns, with the sheet row
   number), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Journal-of-Clinical-Medicine-2026-PMC13705635-10.3390--jcm15207971-fasciotomy-cohort-bmi.git
   cd Journal-of-Clinical-Medicine-2026-PMC13705635-10.3390--jcm15207971-fasciotomy-cohort-bmi
   ```
3. **Install.** You need Python 3. Then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`, `np.random.normal`,
   `np.random.lognormal`), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   BMI (kg/m2): 67 of 67 cells reproduced (SDT rows 4-34, SG rows 35-70)
   Time from injury to fasciotomy (h): 67 of 67 cells reproduced (SDT rows 4-34, SG rows 35-70)
   134 of 134 cells reproduced by np.random.seed(12345) draws 268-334 and 402-468.
   ```
   Success is the last line `134 of 134 ...` and exit status 0. The script writes `compare.csv`,
   with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a Python session:
   ```python
   import numpy as np
   np.random.seed(12345)
   np.random.normal(size=268)                      # draws 0-267
   z = np.random.normal(size=31)                   # draws 268-298
   bmi = 23.80 + 3.00 * (z - z.mean()) / z.std(ddof=1)
   print(np.round(np.clip(bmi, 17, None)[:5], 2))
   ```
   It prints `[23.27 26.   25.84 24.07 17.  ]`, which are the published BMI values of the first
   five SDT patients:

   | printed | sheet cell | published |
   |---|---|---|
   | 23.27 | H4 (Patient_ID 1) | 23.27 |
   | 26.00 | H5 (Patient_ID 2) | 26 |
   | 25.84 | H6 (Patient_ID 3) | 25.84 |
   | 24.07 | H7 (Patient_ID 4) | 24.07 |
   | 17.00 | H8 (Patient_ID 5) | 17 |

## Dataset

The paper reports a retrospective cohort of 67 patients with lower-leg acute compartment syndrome
treated by suture distraction (SDT, n = 31) or skin grafting (SG, n = 36): "Between January 2018
and June 2025, 67 patients who underwent decompressive fasciotomy for lower-leg ACS at our
institution were identified and reviewed retrospectively." (2.1. Patient Demographics and
Clinical Data).

- Data Availability Statement: "The de-identified dataset supporting the findings of this study
  is available as Supplementary Material, including patient demographics, injury and treatment
  characteristics, wound healing parameters, hospital stay, and costs. All personally
  identifiable information has been removed."
- Results: "The de-identified patient-level dataset is provided in Table S1 (Supplementary
  Materials)."
- Supplementary Materials: "Table S1: De-identified patient-level dataset, including patient
  demographics, injury and treatment characteristics, wound healing parameters, hospital stay,
  and costs."
- The sheet's own first row (from the workbook) reads: "De-identified analysis dataset for:
  'Clinical Application of Suture Distraction Technique for Closure of Decompression Incisions
  Following Lower Leg Compartment Syndrome' (JCM-4524462). All identifying information has been
  removed. Smoking was coded 1=yes, 2=no (column G), as requested for source-record
  verification." Its sheet `Variable definitions` describes the two columns as "Hours from injury
  to decompressive fasciotomy" and "Body mass index".
- Table 1 ("Baseline characteristics of the two groups.") reports "Time from injury to
  fasciotomy (h) 4.5 (3.5, 5.2) 5.7 (4.3, 6.5) 0.012" and "BMI (kg/m 2) 23.85 ± 2.88 24.20 ±
  3.20 0.638". The Results call the time difference the "One exception" among the baseline
  features, and the Methods include it as a covariate in the adjusted analysis of the primary
  outcome: "time from injury to fasciotomy was included because it was the only baseline variable
  that differed significantly between groups".

The only sentence of the paper about randomness concerns treatment allocation: "Allocation to SDT
or SG reflected the treating surgeon’s preference and the wound condition rather than a
prespecified randomization schedule." (2.1). The paper names SPSS version 27.0 for its statistics
(2.4. Statistical Analysis).

## Finding

```python
import numpy as np

N_SDT = 31   # sheet rows 4-34
N_SG = 36    # sheet rows 35-70

np.random.seed(12345)

# Draws 0-267: not found in the deposited sheet
unused = np.random.normal(size=268)

# BMI (kg/m2), SDT group: draws 268-298, rescaled to mean 23.80 and SD 3.00
z = np.random.normal(size=N_SDT)
bmi_sdt = 23.80 + 3.00 * (z - z.mean()) / z.std(ddof=1)
bmi_sdt = np.clip(bmi_sdt, 17, None)        # values below 17 become 17
bmi_sdt = np.round(bmi_sdt, 2)

# BMI (kg/m2), SG group: draws 299-334, rescaled to mean 24.20 and SD 3.20
z = np.random.normal(size=N_SG)
bmi_sg = 24.20 + 3.20 * (z - z.mean()) / z.std(ddof=1)
bmi_sg = np.clip(bmi_sg, 17, None)          # no SG value is below 17
bmi_sg = np.round(bmi_sg, 2)

# Draws 335-401: not found in the deposited sheet
unused = np.random.normal(size=67)

# Time from injury to fasciotomy (h), SDT group: draws 402-432, median 4.5 h
time_sdt = np.round(np.random.lognormal(mean=np.log(4.5), sigma=0.30, size=N_SDT), 1)

# Time from injury to fasciotomy (h), SG group: draws 433-468, median 5.5 h
time_sg = np.round(np.random.lognormal(mean=np.log(5.5), sigma=0.32, size=N_SG), 1)

bmi = np.concatenate([bmi_sdt, bmi_sg])     # column H, rows 4-70
time_h = np.concatenate([time_sdt, time_sg])  # column G, rows 4-70
```

- **BMI.** Each group's block of standard normal draws is standardised to sample mean 0 and SD 1
  (SD with `ddof=1`), then scaled to a target mean and SD: 23.80 and 3.00 (SDT), 24.20 and 3.20
  (SG). Two SDT values fall below 17 (16.36 and 16.19, rows 8 and 22) and are 17 in the sheet;
  with them set to 17, the SDT column has mean 23.85 and SD 2.88, the Table 1 values. On a 0.001
  grid these targets are the only round ones that reproduce every cell (`checks.py`, item 4).
- **Time from injury to fasciotomy.** `np.random.lognormal(log(median), sigma)`, that is
  median × exp(sigma × z), rounded to 0.1 h, with median 4.5 h and sigma 0.30 (SDT) and median
  5.5 h and sigma 0.32 (SG).
- **Stream positions.** One seed, read in order: BMI SDT 268-298, BMI SG 299-334, time SDT
  402-432, time SG 433-468; each group's block follows the sheet's row order. Draws 0-267 and
  335-401 are not found in any column of the sheet.
- No column is derived from these two in the sheet. The paper does not say that any values in
  the dataset were simulated or generated.
- To run and check the program, follow "How to reproduce".

## Published vs generated values

Built from `compare.csv`; "generated" is rounded as printed. For BMI rows 8 and 22 the generated
value shown is after the step that sets values below 17 to 17 (before it: 16.36 and 16.19).

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Patient_ID</th><th rowspan="2">Group</th><th colspan="3">BMI (kg/m2)</th><th colspan="3">Time from injury to fasciotomy (h)</th></tr>
<tr><th>draw</th><th>published</th><th>generated</th><th>draw</th><th>published</th><th>generated</th></tr>
<tr><td>4</td><td>1</td><td>SDT</td><td>268</td><td>23.27</td><td>23.27</td><td>402</td><td>5.0</td><td>5.0</td></tr>
<tr><td>5</td><td>2</td><td>SDT</td><td>269</td><td>26.00</td><td>26.00</td><td>403</td><td>4.5</td><td>4.5</td></tr>
<tr><td>6</td><td>3</td><td>SDT</td><td>270</td><td>25.84</td><td>25.84</td><td>404</td><td>6.9</td><td>6.9</td></tr>
<tr><td>7</td><td>4</td><td>SDT</td><td>271</td><td>24.07</td><td>24.07</td><td>405</td><td>5.3</td><td>5.3</td></tr>
<tr><td>8</td><td>5</td><td>SDT</td><td>272</td><td>17.00</td><td>17.00</td><td>406</td><td>5.2</td><td>5.2</td></tr>
<tr><td colspan="9">(rows 9-31 omitted; all in compare.csv)</td></tr>
<tr><td>32</td><td>29</td><td>SDT</td><td>296</td><td>28.88</td><td>28.88</td><td>430</td><td>4.9</td><td>4.9</td></tr>
<tr><td>33</td><td>30</td><td>SDT</td><td>297</td><td>28.88</td><td>28.88</td><td>431</td><td>5.0</td><td>5.0</td></tr>
<tr><td>34</td><td>31</td><td>SDT</td><td>298</td><td>23.32</td><td>23.32</td><td>432</td><td>4.0</td><td>4.0</td></tr>
<tr><td>35</td><td>32</td><td>SG</td><td>299</td><td>26.31</td><td>26.31</td><td>433</td><td>6.3</td><td>6.3</td></tr>
<tr><td>36</td><td>33</td><td>SG</td><td>300</td><td>28.83</td><td>28.83</td><td>434</td><td>5.0</td><td>5.0</td></tr>
<tr><td>37</td><td>34</td><td>SG</td><td>301</td><td>19.79</td><td>19.79</td><td>435</td><td>2.7</td><td>2.7</td></tr>
<tr><td>38</td><td>35</td><td>SG</td><td>302</td><td>22.75</td><td>22.75</td><td>436</td><td>5.6</td><td>5.6</td></tr>
<tr><td>39</td><td>36</td><td>SG</td><td>303</td><td>22.84</td><td>22.84</td><td>437</td><td>6.4</td><td>6.4</td></tr>
<tr><td colspan="9">(rows 40-66 omitted; all in compare.csv)</td></tr>
<tr><td>67</td><td>64</td><td>SG</td><td>331</td><td>19.55</td><td>19.55</td><td>465</td><td>5.7</td><td>5.7</td></tr>
<tr><td>68</td><td>65</td><td>SG</td><td>332</td><td>20.47</td><td>20.47</td><td>466</td><td>5.0</td><td>5.0</td></tr>
<tr><td>69</td><td>66</td><td>SG</td><td>333</td><td>31.31</td><td>31.31</td><td>467</td><td>6.3</td><td>6.3</td></tr>
<tr><td>70</td><td>67</td><td>SG</td><td>334</td><td>21.86</td><td>21.86</td><td>468</td><td>6.6</td><td>6.6</td></tr>
</table>

## Supporting observations

`python checks.py` prints these, with the numbers:

1. **Table 1 is recomputed from the sheet.** Age (44.39 ± 15.35 and 41.69 ± 14.32, p = 0.461),
   sex and smoking (17/31 and 15/36, Yates chi-square p = 0.406), open fracture (p = 1.000),
   wound length (22.0 (20.0, 23.5) and 22.0 (20.0, 24.25), p = 0.462), wound width (p = 0.841),
   time from injury to fasciotomy (4.5 (3.5, 5.2) and 5.65 (4.325, 6.5), Mann-Whitney
   p = 0.012) and BMI (23.85 ± 2.88 and 24.20 ± 3.20, t-test p = 0.638) all agree with Table 1
   at its printed precision, as do the cohort's "mean age of 42.94 ± 14.76 years (range, 16–74
   years)" and "32 males and 35 females". The two wound-area rows and diabetes are not in the
   sheet.
2. **Table 2 is recomputed from the sheet**: the medians and quartiles of number of operations,
   suture tightening sessions, wound healing time, hospital stay and costs, and the
   Hodges-Lehmann estimates 1.0, 5.0, 19.0 and 12,450.
3. **The adjusted analysis uses the generated time column.** Regressing log wound healing time
   on group, time from injury to fasciotomy and wound width gives a ratio of 1.412 (95% CI 1.303
   to 1.531); adding age gives 1.420 (1.311 to 1.539). Both equal the paper's Results.
4. **BMI constants.** The SDT targets 23.80 and 3.00 are the single point on a 0.001 grid that
   reproduces every SDT cell; SG gives 24.20 with SD 3.200-3.201. Without the standardising
   step, no plain `normal(m, s)` on a 0.01 grid reproduces more than 20 of 31 (SDT) or 32 of 36
   (SG) cells.
5. **Time constants.** Median 4.50 (sigma 0.300-0.302) for SDT and 5.50 (sigma 0.320) for SG
   are the only grid points (median step 0.01) that reproduce every cell. The sheet's medians
   are 4.5 and 5.65.
6. **Other columns.** For the other eleven columns, the largest correlation with any group-sized
   window of the unused draws 0-267 and 335-401 is between 0.45 and 0.60, against 0.9989 to 1.0000
   for BMI and log time with their own draws.
7. **Row order.** Age is in ascending order within each group except at sheet rows 19, 22 and 30
   (SDT) and 59, 62, 63 and 68 (SG); BMI and time follow the draw order in the sheet's row order.
8. **Quartile definition.** All 26 published quartiles in Tables 1 and 2 equal NumPy's default
   linear interpolation (also pandas' default and Excel's QUARTILE.INC). SPSS's default
   "weighted average" definition agrees with 15 of 26; for example it gives time SDT Q1 3.4
   (published 3.5) and costs SG 11,814.5 and 16,719.75 (published 11,971.5 and 16,631.25). The
   paper names SPSS 27.0 for its statistics.

## Figures

The paper's two figures are a patient flowchart and clinical photographs; neither plots BMI or
time from injury to fasciotomy, so there is no figure comparison.

## Not explained

- **Draws 0-267 and 335-401** (268 = 4 × 67 and 67 draws) of the same stream are not found in
  any column of the sheet in its row order (`checks.py`, item 6). They may belong to columns that
  were later sorted, edited or replaced, or to values not in the sheet; this was not established.
- **The other columns** (sex, age, smoking, open fracture, wound length and width, number of
  operations, wound healing time, suture tightening sessions, hospital stay, costs) are not
  reproduced. `rngdetect screen` (CPU, ordered, sorted and trend passes against its main index of
  34,246 streams) found no match in any of the 23 per-group columns of these eleven columns and
  the time column; the inputs and
  outputs are under `screen/`. (The screen fits value = a + b × draw, so it does not match the
  time column, whose values are exponentials of the draws; `replay.py` does.) Age is in ascending
  order within each group except at a few rows (`checks.py`, item 7).
- **Why both BMI groups are rescaled to exact targets while the SDT column then differs from
  its target** (23.80 and 3.00 before values below 17 are set to 17; 23.85 and 2.88 after) is
  not known.

## Open checks

- The Methods say that "4 patients in the SDT group and 6 in the SG group had previously been
  included in our earlier report on the suture-stretching technique for lower-limb skin defects
  [11]" (Pan et al. 2025, *J. Orthop. Surg. Res.* 20:46). That report was not compared with this
  dataset.
- The workbook's first row says the smoking coding was given "as requested for source-record
  verification", which suggests the sheet was prepared or revised during review (received
  10 August 2026, revised 1 October 2026). Earlier versions of the dataset were not seen.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.normal`, `np.random.lognormal` and `RandomState.standard_normal` all take the same
  legacy polar-method Gaussian stream, so draw *k* is the same number in each; the screen found
  BMI at stream positions 268-334 of `numpy_legacy:normal:even` with seed 12345.
- In `compare.csv`, `generated` is the exact value before rounding (after the step that sets
  values below 17 to 17), and `*_draw` is the 0-based stream position.
- The replay kit below fits each BMI block as `a + b × draw` (23.8283 + 2.8612 z for SG and
  24.5558 + 3.2033 z for SDT); these are the standardise-and-scale recipe written out for that
  block's own sample mean and SD. The kit claims 65 of the 67 BMI cells: it sets aside the two
  SDT cells printed as 17 (rows 8 and 22), which `replay.py` reproduces with the step that sets
  values below 17 to 17. The kit does not cover the time column.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | jcm-4524462-supplementary.xlsx [De-identified dataset] H35:H70 | `np.random.seed(12345)`, then `np.random.normal(23.8283, 2.8612, 335)` | — | 299–334 | 36 of 36 |
| F1B2 | jcm-4524462-supplementary.xlsx [De-identified dataset] H4:H34 | `np.random.seed(12345)`, then `np.random.normal(24.5558, 3.2033, 299)` | — | 268–298 | 29 of 29 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `de_identified_dataset.csv` | transcription of sheet `De-identified dataset` (rows 4-70, all columns, with sheet row) |
| `replay.py` | regenerates BMI and time with NumPy and compares all 134 cells; writes `compare.csv` |
| `compare.csv` | per patient: draw, published, generated, diff for BMI and time |
| `checks.py` | Table 1, Table 2 and regression recomputed; constant grids; other columns vs unused draws |
| `screen/` | `rngdetect screen` inputs (other columns, per group) and their result files |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This work was supported by the Hospital-Level Scientific Research Fund of Beijing Jishuitan Hospital Guizhou Hospital (2025) (grant no. JGYYK[2025]12). The funders had no role in the design of the study; in the collection, analyses, or interpretation of data; in the writing of the manuscript; or in the decision to publish the results."
