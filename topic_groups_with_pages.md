# Topic Groups with Pages — voyage-3-large Context Check
## voyage-3-large: 32,000 token limit ≈ 100 pages max per group
## Tokens estimated at: 1 page ≈ 320 tokens (mixed text/formulas)

---

## GROUP 1 — Logistic Regression / PD Model
**Priority: CORE — primary PD model method**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch4 | Classification | 135–196 = **62 pages** |
| ESL | Ch4 | Linear Methods for Classification | 101–148 = **48 pages** |
| Baesens | Ch5 | Credit Scoring | 137–178 = **42 pages** |
| Siddiqi | Ch5 | Scorecard Development | 135–186 = **52 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 204 |
| Est. tokens | ~65,000 |
| Fits voyage-3-large (32k)? | ❌ TOO LARGE — split into 2 groups |

**Split suggestion:**
- Group 1A: ISLP Ch4 + ESL Ch4 = 110 pages = ~35,000 tokens ⚠️ tight
- Group 1B: Baesens Ch5 + Siddiqi Ch5 = 94 pages = ~30,000 tokens ✓

---

## GROUP 2 — Survival Analysis / Time-to-Default
**Priority: CORE — Freddie Mac time-to-default model**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch11 | Survival Analysis | 477–530 = **54 pages** |
| ESL | Ch8 | Model Inference and Averaging | 261–296 = **36 pages** |
| Baesens | Ch6 | PD Discrete-Time Hazard | 179–218 = **40 pages** |
| Baesens | Ch7 | PD Continuous-Time Hazard | 219–256 = **38 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 168 |
| Est. tokens | ~54,000 |
| Fits voyage-3-large (32k)? | ❌ TOO LARGE — split into 2 groups |

**Split suggestion:**
- Group 2A: ISLP Ch11 + ESL Ch8 = 90 pages = ~29,000 tokens ✓
- Group 2B: Baesens Ch6 + Baesens Ch7 = 78 pages = ~25,000 tokens ✓

---

## GROUP 3 — Model Validation / Gini / KS / AUC
**Priority: CORE — validation for all 8 deliverables**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch5 | Resampling Methods | 197–228 = **32 pages** |
| ESL | Ch7 | Model Assessment and Selection | 219–260 = **42 pages** |
| Baesens | Ch12 | Stress Testing and Validation | 431–504 = **74 pages** |
| Siddiqi | Ch7 | Model Performance Evaluation | 213–252 = **40 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 188 |
| Est. tokens | ~60,000 |
| Fits voyage-3-large (32k)? | ❌ TOO LARGE — split into 2 groups |

**Split suggestion:**
- Group 3A: ISLP Ch5 + ESL Ch7 = 74 pages = ~24,000 tokens ✓
- Group 3B: Baesens Ch12 + Siddiqi Ch7 = 114 pages = ~36,000 tokens ⚠️ tight
- Group 3B alternative: Baesens Ch12 alone = 74 pages = ~24,000 tokens ✓

---

## GROUP 4 — Boosting / XGBoost / Ensemble
**Priority: CORE — alternative PD model**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch8 | Tree-Based Methods | 335–378 = **44 pages** |
| ESL | Ch10 | Boosting and Additive Trees | 337–388 = **52 pages** |
| ESL | Ch15 | Random Forests | 587–604 = **18 pages** |
| Hands-on | Ch7 | Ensemble Learning and RF | 239–290 = **52 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 166 |
| Est. tokens | ~53,000 |
| Fits voyage-3-large (32k)? | ❌ TOO LARGE — split into 2 groups |

**Split suggestion:**
- Group 4A: ESL Ch10 + ESL Ch15 = 70 pages = ~22,000 tokens ✓
- Group 4B: ISLP Ch8 + Hands-on Ch7 = 96 pages = ~31,000 tokens ✓

---

## GROUP 5 — LGD Regression / Loss Severity
**Priority: CORE — EL = PD × LGD × EAD**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch3 | Linear Regression | 69–134 = **66 pages** |
| ESL | Ch3 | Linear Methods for Regression | 43–100 = **58 pages** |
| Baesens | Ch10 | LGD Modelling | 343–392 = **50 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 174 |
| Est. tokens | ~56,000 |
| Fits voyage-3-large (32k)? | ❌ TOO LARGE — split into 2 groups |

**Split suggestion:**
- Group 5A: ISLP Ch3 + ESL Ch3 = 124 pages = ~40,000 tokens ⚠️ slightly over
- Group 5A better: ISLP Ch3 alone = 66 pages = ~21,000 tokens ✓ + ESL Ch3 alone = 58 pages ✓
- Group 5B: Baesens Ch10 alone = 50 pages = ~16,000 tokens ✓

---

## GROUP 6 — Feature Selection / Regularisation
**Priority: High — Lasso/Ridge for PD feature engineering**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch6 | Linear Model Selection | 229–292 = **64 pages** |
| ESL | Ch3 | Linear Methods (Ridge/Lasso sections) | 43–100 = **58 pages** |
| Baesens | Ch4 | Data Preprocessing / WoE | 93–136 = **44 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 166 |
| Est. tokens | ~53,000 |
| Fits voyage-3-large (32k)? | ❌ TOO LARGE — split |

**Split suggestion:**
- Group 6A: ISLP Ch6 + Baesens Ch4 = 108 pages = ~35,000 tokens ⚠️ tight
- Group 6B: ESL Ch3 = 58 pages = ~19,000 tokens ✓

---

## GROUP 7 — WoE / IV / Scorecard (Unique to Siddiqi + Baesens)
**Priority: CORE — no ISLP/ESL equivalent**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| Baesens | Ch4 | Data Preprocessing / WoE | 93–136 = **44 pages** |
| Siddiqi | Ch4 | Weight of Evidence and IV | 91–134 = **44 pages** |
| Siddiqi | Ch6 | Scorecard Scaling / PDO | 187–212 = **26 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 114 |
| Est. tokens | ~36,000 |
| Fits voyage-3-large (32k)? | ⚠️ slightly over |

**Split suggestion:**
- Group 7A: Baesens Ch4 + Siddiqi Ch4 = 88 pages = ~28,000 tokens ✓
- Group 7B: Siddiqi Ch6 alone = 26 pages = ~8,000 tokens ✓ (combine with Group 8)

---

## GROUP 8 — EDA / Statistical Foundations
**Priority: High — data understanding for all models**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch2 | Statistical Learning | 15–68 = **54 pages** |
| ESL | Ch2 | Overview of Supervised Learning | 9–42 = **34 pages** |
| Baesens | Ch3 | Exploratory Data Analysis | 57–92 = **36 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 124 |
| Est. tokens | ~40,000 |
| Fits voyage-3-large (32k)? | ❌ slightly over |

**Split suggestion:**
- Group 8A: ISLP Ch2 + ESL Ch2 = 88 pages = ~28,000 tokens ✓
- Group 8B: Baesens Ch3 = 36 pages = ~12,000 tokens ✓ (combine with Group 7B)

---

## GROUP 9 — Bootstrap / Confidence Intervals
**Priority: High — backtesting confidence intervals**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch5 | Resampling Methods | 197–228 = **32 pages** |
| ESL | Ch8 | Model Inference and Averaging | 261–296 = **36 pages** |
| Baesens | Ch12 | Validation (bootstrap sections) | 431–504 = **74 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 142 |
| Est. tokens | ~45,000 |
| Fits voyage-3-large (32k)? | ❌ split (overlaps with Group 3) |

Note: overlaps with Group 3 — combine Groups 3 and 9

---

## GROUP 10 — Clustering / Segmentation
**Priority: Medium — loan portfolio segmentation**

| Book | Chapter | Title | Pages |
|------|---------|-------|-------|
| ISLP | Ch12 | Unsupervised Learning | 531–594 = **64 pages** |
| ESL | Ch14 | Unsupervised Learning | 485–586 = **102 pages** |

| Metric | Value |
|--------|-------|
| Total pages | 166 |
| Est. tokens | ~53,000 |
| Fits voyage-3-large (32k)? | ❌ TOO LARGE |

**Split suggestion:**
- Group 10A: ISLP Ch12 = 64 pages = ~20,000 tokens ✓
- Group 10B: ESL Ch14 = 102 pages = ~33,000 tokens ⚠️ tight

---

## STAND-ALONE CHAPTERS (no cross-book embedding needed)

| Book | Chapter | Title | Pages | Tokens | Fits? |
|------|---------|-------|-------|--------|-------|
| Baesens | Ch8 | Low Default Portfolios | 36 | ~11,500 | ✓ |
| Baesens | Ch9 | Default Correlations | 50 | ~16,000 | ✓ |
| Baesens | Ch11 | EAD Modelling | 38 | ~12,000 | ✓ |
| Siddiqi | Ch8 | Reject Inference | 32 | ~10,000 | ✓ |
| Siddiqi | Ch10 | Regulatory Environment | 22 | ~7,000 | ✓ |
| Hands-on | Ch2 | End-to-End ML Project | 60 | ~19,000 | ✓ |
| ESL | Ch17 | Graphical Models | 24 | ~7,700 | ✓ |
| ISLP | Ch13 | Multiple Testing | 13 | ~4,000 | ✓ |

All stand-alone chapters fit comfortably — no splitting needed.

---

## FINAL RECOMMENDED GROUPS — After Splitting

| Group | Books + Chapters | Pages | Est. Tokens | Fits 32k? |
|-------|-----------------|-------|-------------|-----------|
| 1A | ISLP Ch4 + ESL Ch4 | 110 | ~35,000 | ⚠️ tight |
| 1B | Baesens Ch5 + Siddiqi Ch5 | 94 | ~30,000 | ✓ |
| 2A | ISLP Ch11 + ESL Ch8 | 90 | ~29,000 | ✓ |
| 2B | Baesens Ch6 + Baesens Ch7 | 78 | ~25,000 | ✓ |
| 3A | ISLP Ch5 + ESL Ch7 | 74 | ~24,000 | ✓ |
| 3B | Baesens Ch12 + Siddiqi Ch7 | 114 | ~36,000 | ⚠️ tight |
| 4A | ESL Ch10 + ESL Ch15 | 70 | ~22,000 | ✓ |
| 4B | ISLP Ch8 + Hands-on Ch7 | 96 | ~31,000 | ✓ |
| 5A | ISLP Ch3 | 66 | ~21,000 | ✓ |
| 5B | ESL Ch3 | 58 | ~19,000 | ✓ |
| 5C | Baesens Ch10 | 50 | ~16,000 | ✓ |
| 6A | ISLP Ch6 + Baesens Ch4 | 108 | ~35,000 | ⚠️ tight |
| 6B | ESL Ch3 (regularisation) | 58 | ~19,000 | ✓ |
| 7A | Baesens Ch4 + Siddiqi Ch4 | 88 | ~28,000 | ✓ |
| 7B | Siddiqi Ch6 + Baesens Ch3 | 62 | ~20,000 | ✓ |
| 8A | ISLP Ch2 + ESL Ch2 | 88 | ~28,000 | ✓ |
| 10A | ISLP Ch12 | 64 | ~20,000 | ✓ |
| 10B | ESL Ch14 | 102 | ~33,000 | ⚠️ tight |

**Total groups: 18**
**Groups that fit comfortably (✓): 14**
**Groups that are tight (⚠️): 4 — Groups 1A, 3B, 6A, 10B**

For tight groups — reduce by taking only the most relevant sections
not the full chapter. For example Group 1A:
  ISLP Ch4 pp.135-170 (logistic regression sections only) = ~35 pages
  ESL Ch4 pp.101-130 (LDA + logistic sections only) = ~30 pages
  Combined = 65 pages = ~21,000 tokens ✓ comfortable

---

## COST ESTIMATE — voyage-3-large

| Item | Value |
|------|-------|
| Total groups | 18 |
| Avg pages per group | ~80 |
| Total pages embedded | ~1,440 |
| Total tokens | ~460,000 |
| voyage-3-large price | $0.12 per million tokens |
| **Total embedding cost** | **~$0.06 — six cents** |

