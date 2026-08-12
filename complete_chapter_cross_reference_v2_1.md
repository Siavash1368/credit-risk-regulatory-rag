# Complete Chapter Cross-Reference Table
## ISLP ↔ ESL ↔ Baesens — All Chapters

---

## ISLP (Introduction to Statistical Learning — Python Edition)
13 Chapters + Glossary

| # | Chapter Title | Credit Risk Relevance | Cross-links |
|---|--------------|----------------------|-------------|
| 1 | Introduction | Low — overview only | — |
| 2 | Statistical Learning | High — bias-variance, KNN, regression | ESL Ch2, Baesens Ch3 |
| 3 | Linear Regression | High — LGD regression models | ESL Ch3, Baesens Ch7 |
| 4 | Classification | **CORE** — logistic regression, LDA, QDA | ESL Ch4, Baesens Ch5 |
| 5 | Resampling Methods | High — cross-validation, bootstrap | ESL Ch7, Baesens Ch6 |
| 6 | Linear Model Selection | High — ridge, lasso, feature selection | ESL Ch3, Baesens Ch5 |
| 7 | Beyond Linearity | Medium — splines, GAMs | ESL Ch5, Ch9 |
| 8 | Tree-Based Methods | High — RF, XGBoost, boosting | ESL Ch9, Ch10, Baesens Ch5 |
| 9 | Support Vector Machines | Low — limited regulatory use | ESL Ch12 |
| 10 | Deep Learning | Low — interpretability concerns | ESL Ch11 |
| 11 | Survival Analysis | **CORE** — time-to-default, Cox PH | ESL Ch8, Baesens Ch6+Ch7 |
| 12 | Unsupervised Learning | Medium — PCA, K-means clustering | ESL Ch14, Baesens Ch4 |
| 13 | Multiple Testing | Medium — model comparison | ESL Ch18 |

---

## ESL (Elements of Statistical Learning — 2nd Edition)
18 Chapters + Glossary

| # | Chapter Title | Credit Risk Relevance | Cross-links |
|---|--------------|----------------------|-------------|
| 1 | Introduction | Low — overview | — |
| 2 | Overview of Supervised Learning | High — statistical foundations | ISLP Ch2, Baesens Ch3 |
| 3 | Linear Methods for Regression | High — OLS, ridge, lasso, subset selection | ISLP Ch3+Ch6, Baesens Ch7 |
| 4 | Linear Methods for Classification | **CORE** — LDA, logistic regression math | ISLP Ch4, Baesens Ch5 |
| 5 | Basis Expansions and Regularisation | Medium — splines, smoothing | ISLP Ch7 |
| 6 | Kernel Smoothing Methods | Low — mostly theoretical | — |
| 7 | Model Assessment and Selection | **CORE** — bias-variance, AIC, BIC, CV | ISLP Ch5, Baesens Ch6 |
| 8 | Model Inference and Averaging | High — bootstrap, Bayesian, EM | ISLP Ch5+Ch11, Baesens Ch6 |
| 9 | Additive Models, Trees, Related | High — CART, GAMs, MARS | ISLP Ch7+Ch8, Baesens Ch5 |
| 10 | Boosting and Additive Trees | **CORE** — gradient boosting, XGBoost foundation | ISLP Ch8, Baesens Ch5 |
| 11 | Neural Networks | Low — interpretability concerns | ISLP Ch10 |
| 12 | Support Vector Machines | Low — limited regulatory use | ISLP Ch9 |
| 13 | Prototype Methods and KNN | Medium — KNN, LVQ, clustering | ISLP Ch2+Ch12 |
| 14 | Unsupervised Learning | Medium — PCA, K-means, ICA | ISLP Ch12, Baesens Ch4 |
| 15 | Random Forests | High — alternative PD model | ISLP Ch8, Baesens Ch5 |
| 16 | Ensemble Learning | High — stacking, boosting combinations | ISLP Ch8 |
| 17 | Graphical Models | Low — mostly theoretical | — |
| 18 | High Dimensional Problems | Medium — p > n, lasso, multiple testing | ISLP Ch6+Ch13 |

---

## Baesens Credit Risk Analytics (2016)
12 Chapters + Glossary

| # | Chapter Title | Credit Risk Relevance | Cross-links |
|---|--------------|----------------------|-------------|
| 1 | Introduction to Credit Risk Analytics | **CORE** — PD/LGD/EAD framework, Basel | — |
| 2 | Introduction to SAS Software | Low — SAS specific, skip for Python | — |
| 3 | Exploratory Data Analysis | **CORE** — EDA for credit data | ISLP Ch2, ESL Ch2 |
| 4 | Data Preprocessing for Credit Risk | **CORE** — WoE, missing values, outliers | ISLP Ch2+Ch6, ESL Ch3 |
| 5 | Credit Scoring | **CORE** — logistic regression, scorecard, RF, trees | ISLP Ch4+Ch8, ESL Ch4+Ch10 |
| 6 | PD — Discrete-Time Hazard Models | **CORE** — discrete survival, vintage PD | ISLP Ch11, ESL Ch7+Ch8 |
| 7 | PD — Continuous-Time Hazard Models | **CORE** — Cox PH, parametric survival | ISLP Ch11, ESL Ch8 |
| 8 | Low Default Portfolios | High — LDP techniques, Bayesian | ESL Ch8 |
| 9 | Default Correlations and Credit Portfolio | High — portfolio credit risk | ESL Ch16 |
| 10 | LGD Modelling | **CORE** — loss severity, regression, survival | ISLP Ch3+Ch11, ESL Ch3 |
| 11 | EAD Modelling | High — exposure at default, CCF | ISLP Ch3, ESL Ch3 |
| 12 | Stress Testing and Validation | **CORE** — backtesting, stress scenarios, PSI | ISLP Ch5, ESL Ch7 |

---

## Siddiqi Intelligent Credit Scoring (2017)
10 Chapters + Glossary

| # | Chapter Title | Credit Risk Relevance | Cross-links |
|---|--------------|----------------------|-------------|
| 1 | Introduction to Credit Scoring | **CORE** — scorecard overview | Baesens Ch5 |
| 2 | Data and Sampling | High — sample design, observation window | Baesens Ch3+Ch4 |
| 3 | Exploratory Data Analysis | High — characteristic analysis | Baesens Ch3, ISLP Ch2 |
| 4 | Weight of Evidence and IV | **CORE** — WoE binning, IV thresholds | Baesens Ch4+Ch5 |
| 5 | Scorecard Development | **CORE** — logistic regression scorecard | Baesens Ch5, ISLP Ch4 |
| 6 | Scorecard Scaling | **CORE** — PDO, points, odds | Baesens Ch5 |
| 7 | Model Performance Evaluation | **CORE** — Gini, KS, AUC, Lorenz | Baesens Ch12, ISLP Ch5 |
| 8 | Reject Inference | High — sample bias correction | Baesens Ch4 |
| 9 | Implementation and Monitoring | **CORE** — PSI, CSI, override analysis | Baesens Ch12 |
| 10 | Regulatory and Business Environment | **CORE** — Basel, FCRA compliance | All regulation docs |

---

## Hands-on Machine Learning (Géron, 3rd Edition)
19 Chapters + Glossary

| # | Chapter Title | Credit Risk Relevance | Cross-links |
|---|--------------|----------------------|-------------|
| 1 | The Machine Learning Landscape | Low — overview | — |
| 2 | End-to-End ML Project | **CORE** — full pipeline best practice | Baesens Ch3+Ch4 |
| 3 | Classification | High — precision/recall, ROC | ISLP Ch4, Baesens Ch5 |
| 4 | Training Models | High — gradient descent, regularisation | ISLP Ch6, ESL Ch3 |
| 5 | Support Vector Machines | Low — limited regulatory use | ISLP Ch9 |
| 6 | Decision Trees | High — CART implementation | ISLP Ch8, Baesens Ch5 |
| 7 | Ensemble Learning and RF | **CORE** — RF, XGBoost, stacking | ISLP Ch8, ESL Ch15+Ch16 |
| 8 | Dimensionality Reduction | Medium — PCA for feature reduction | ISLP Ch12, ESL Ch14 |
| 9 | Unsupervised Learning | Medium — K-means, DBSCAN | ISLP Ch12 |
| 10 | Neural Networks with Keras | Low — interpretability issues | ISLP Ch10, ESL Ch11 |
| 11-19 | Deep Learning (various) | Low — not regulatory-friendly | — |

---

## COMPLETE CROSS-REFERENCE — Grouped by Topic

| Topic | ISLP | ESL | Baesens | Siddiqi | Hands-on ML |
|-------|------|-----|---------|---------|-------------|
| **Statistical foundations** | Ch2 | Ch2 | Ch3 | Ch3 | Ch2 |
| **Linear regression / LGD** | Ch3 | Ch3 | Ch10,Ch11 | — | Ch4 |
| **Logistic regression / PD** | Ch4 | Ch4 | Ch5 | Ch5 | Ch3 |
| **Feature selection / Lasso** | Ch6 | Ch3 | Ch4 | Ch4 | Ch4 |
| **WoE / IV binning** | — | — | Ch4 | Ch4 | — |
| **Scorecard development** | — | — | Ch5 | Ch5,Ch6 | — |
| **Resampling / Bootstrap** | Ch5 | Ch7,Ch8 | Ch12 | Ch7 | — |
| **Model validation** | Ch5 | Ch7 | Ch12 | Ch7 | Ch3 |
| **Splines / GAMs** | Ch7 | Ch5,Ch9 | — | — | — |
| **Decision trees / CART** | Ch8 | Ch9 | Ch5 | — | Ch6 |
| **Random Forest** | Ch8 | Ch15 | Ch5 | — | Ch7 |
| **Boosting / XGBoost** | Ch8 | Ch10 | Ch5 | — | Ch7 |
| **Ensemble methods** | Ch8 | Ch16 | — | — | Ch7 |
| **Survival / time-to-default** | Ch11 | Ch8 | Ch6,Ch7 | — | — |
| **PCA / Dimensionality** | Ch12 | Ch14 | — | — | Ch8 |
| **Clustering / Segmentation** | Ch12 | Ch13,Ch14 | Ch4 | — | Ch9 |
| **Multiple testing** | Ch13 | Ch18 | — | — | — |
| **Monitoring / PSI** | — | — | Ch12 | Ch9 | — |
| **Stress testing** | — | — | Ch12 | — | — |
| **Low default portfolios** | — | — | Ch8 | — | — |
| **Default correlations** | — | — | Ch9 | — | — |
| **EAD modelling** | — | — | Ch11 | — | — |

---

## PRIORITY FOR PHASE 2 EMBEDDING

### Highest priority (directly needed for Freddie Mac project):
1. **Survival/time-to-default**: ISLP Ch11 + ESL Ch8 + Baesens Ch6 + Baesens Ch7
2. **Logistic regression/PD**: ISLP Ch4 + ESL Ch4 + Baesens Ch5 + Siddiqi Ch5
3. **Model validation**: ISLP Ch5 + ESL Ch7 + Baesens Ch12 + Siddiqi Ch7
4. **Boosting/XGBoost**: ISLP Ch8 + ESL Ch10 + Baesens Ch5 + Hands-on Ch7
5. **LGD regression**: ISLP Ch3 + ESL Ch3 + Baesens Ch10

### High priority (supporting deliverables):
6. **Feature selection**: ISLP Ch6 + ESL Ch3 + Baesens Ch4 + Siddiqi Ch4
7. **WoE/IV/Scorecard**: Baesens Ch4+Ch5 + Siddiqi Ch4+Ch5+Ch6 (no ISLP/ESL equivalent)
8. **Stress testing**: Baesens Ch12 (unique to Baesens — no cross-book)
9. **Bootstrap/resampling**: ISLP Ch5 + ESL Ch7+Ch8 + Baesens Ch12

### Medium priority:
10. **Random Forest**: ISLP Ch8 + ESL Ch15 + Hands-on Ch7
11. **Clustering**: ISLP Ch12 + ESL Ch14 + Baesens Ch4
12. **Statistical foundations**: ISLP Ch2 + ESL Ch2 + Baesens Ch3

---

## COMPLETE TOPIC COVERAGE — INCLUDING ALL MISSING CHAPTERS

| Topic | ISLP | ESL | Baesens | Siddiqi | Hands-on ML |
|-------|------|-----|---------|---------|-------------|
| **Overview / Introduction** | Ch1 | Ch1 | Ch1 | Ch1 | Ch1 |
| **Statistical foundations** | Ch2 | Ch2 | Ch3 | Ch3 | Ch2 |
| **Linear regression / LGD** | Ch3 | Ch3 | Ch10,Ch11 | — | Ch4 |
| **Logistic regression / PD** | Ch4 | Ch4 | Ch5 | Ch5 | Ch3 |
| **Feature selection / Lasso** | Ch6 | Ch3 | Ch4 | Ch4 | Ch4 |
| **WoE / IV binning** | — | — | Ch4 | Ch4 | — |
| **Scorecard development** | — | — | Ch5 | Ch5,Ch6 | — |
| **Scorecard scaling / PDO** | — | — | — | Ch6 | — |
| **Resampling / Bootstrap** | Ch5 | Ch7,Ch8 | Ch12 | Ch7 | — |
| **Model validation / Gini/KS** | Ch5 | Ch7 | Ch12 | Ch7 | Ch3 |
| **Splines / GAMs** | Ch7 | Ch5,Ch9 | — | — | — |
| **Kernel smoothing** | — | Ch6 | — | — | — |
| **Decision trees / CART** | Ch8 | Ch9 | Ch5 | — | Ch6 |
| **Random Forest** | Ch8 | Ch15 | Ch5 | — | Ch7 |
| **Boosting / XGBoost** | Ch8 | Ch10 | Ch5 | — | Ch7 |
| **Ensemble / Stacking** | Ch8 | Ch16 | — | — | Ch7 |
| **SVM** | Ch9 | Ch12 | — | — | Ch5 |
| **Neural networks** | Ch10 | Ch11 | — | — | Ch10-19 |
| **Survival / time-to-default** | Ch11 | Ch8 | Ch6,Ch7 | — | — |
| **PCA / Dimensionality** | Ch12 | Ch14 | — | — | Ch8 |
| **Clustering / Segmentation** | Ch12 | Ch13,Ch14 | Ch4 | — | Ch9 |
| **Multiple testing** | Ch13 | Ch18 | — | — | — |
| **Graphical models** | — | Ch17 | — | — | — |
| **High dimensional (p>n)** | Ch13 | Ch18 | — | — | — |
| **Monitoring / PSI / CSI** | — | — | Ch12 | Ch9 | — |
| **Stress testing** | — | — | Ch12 | — | — |
| **Low default portfolios** | — | — | Ch8 | — | — |
| **Default correlations** | — | — | Ch9 | — | — |
| **EAD modelling** | — | — | Ch11 | — | — |
| **Reject inference** | — | — | — | Ch8 | — |
| **Data sampling / window** | — | — | Ch3 | Ch2 | Ch2 |
| **Regulatory compliance** | — | — | Ch1,Ch12 | Ch10 | — |
| **End-to-end ML pipeline** | — | — | — | — | Ch2 |
| **SAS software** | — | Ch2 | — | — | — |

---

## CHAPTERS WITH NO CROSS-BOOK EQUIVALENT (stand-alone)

These chapters are unique to one book — no cross-book embedding needed:

| Chapter | Book | Why unique |
|---------|------|-----------|
| Baesens Ch8 | Low Default Portfolios | Specialist credit topic — no equivalent elsewhere |
| Baesens Ch9 | Default Correlations | Portfolio credit risk — unique to Baesens |
| Baesens Ch11 | EAD Modelling | Credit-specific — no ML book equivalent |
| Siddiqi Ch6 | Scorecard Scaling/PDO | Unique practitioner knowledge |
| Siddiqi Ch8 | Reject Inference | Credit-specific sampling bias correction |
| Siddiqi Ch10 | Regulatory Environment | Compliance-specific |
| ESL Ch6 | Kernel Smoothing | Theoretical — low credit risk value |
| ESL Ch17 | Graphical Models | Research topic — low practical value |
| Hands-on Ch2 | End-to-End Pipeline | Python engineering — useful standalone |
| ISLP Ch13 | Multiple Testing | Statistical — useful standalone |
