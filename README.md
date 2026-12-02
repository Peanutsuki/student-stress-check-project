# Student Stress Check

Applied data science project and Streamlit web application built on the University of Anbar student psychological stress survey ($N = 610$, Mendeley Data DOI: `10.17632/428whwsk6c.2`). It provides a 15-item **Self-Check** view for students and a **Campus Insights** view for guidance counselors, framed as a non-clinical decision-support tool rather than a medical diagnosis.

**Live App:** [https://peanutsuki-student-stress-check-project-appapp-m8suqc.streamlit.app/](https://peanutsuki-student-stress-check-project-appapp-m8suqc.streamlit.app/)  
**Repository:** [https://github.com/Peanutsuki/student-stress-check-project](https://github.com/Peanutsuki/student-stress-check-project)  
**Group:** Group 12 — CSDS 312 

---

## Problem, Beneficiaries & Objectives

- **Problem:** Survey findings on student stress often stay locked in raw tables or static reports, leaving students without a simple way to see how their stress compares across domains and counselors without a structured cohort view.
- **Beneficiaries:** University students (self-reflection and support guidance), campus guidance counselors / student affairs staff (group comparisons and intake framing), and institutional wellbeing initiatives.
- **Objectives:**
  1. Audit and prepare the 610-respondent dataset across its raw, encoded, and clustering files (`notebooks/01_data_audit.ipynb`).
  2. Test and validate four stress dimensions (*Exams & sleep*, *Study difficulty*, *Financial*, *Social*) using correlation, PCA, factor analysis, reliability checks, ordinal/split-sample validation, and item-level sensitivity checks (`notebooks/02_cleaning_features.ipynb`).
  3. Analyze demographic patterns, test for confounding (including multivariable HC3 OLS regression), and engineer triage features (`notebooks/03_eda.ipynb`).
  4. Validate K-means stress groups ($K=2..6$, silhouette, bootstrap ARI, alternative clustering, and total-score tertile comparison) and evaluate leak-free demographics-only classification (`notebooks/04_clustering_validation.ipynb`, `notebooks/05_demographic_model.ipynb`).
  5. Serve pre-computed summary models through a privacy-preserving Streamlit app backed by modular `src/` code and automated checks in `tests/`.

---

## Key Analytical Takeaways

- **Stress Dimensions:** Four domains (*Exams & sleep*, *Study difficulty*, *Financial*, *Social*) capture the main item clusters; `Q14` is kept in `total_score` (`15–75`) rather than forcing it into a dimension score.
- **Demographics & Triage:** Gender shows the strongest difference in total stress, age drives financial strain after controlling for marital status in OLS regression, and engineered indicators distinguish single-area *Moderate* stress from broader, higher-severity *Higher* stress.
- **Continuum vs. Prediction:** Weak cluster separation (silhouette `0.145` at $K=3$) supports treating stress groups as descriptive segments of a continuum alongside percentiles, while demographics-only models perform only slightly above baseline (`42.1%–44.6%` vs. `39.5%`) and are not used for individual prediction.

---

## Project Structure

```text
student-stress-check-project/
├── .streamlit/
│   └── config.toml
├── app/
│   ├── assets/
│   │   └── logo.svg
│   ├── views/
│   │   ├── about.py
│   │   ├── insights.py
│   │   └── self_check.py
│   ├── app.py
│   └── ui.py
├── data/
│   └── raw/
│       ├── Clustering_dataset.xlsx
│       ├── Encoded_dataset.xlsx
│       ├── Raw_dataset.xlsx
│       └── Student_Stress_Questionnaire.docx
├── docs/
│   ├── data_dictionary.md
│   ├── eda_findings.md
│   └── methodology_and_ethics.md
├── models/
│   ├── insights.json
│   └── reference.json
├── notebooks/
│   ├── 01_data_audit.ipynb
│   ├── 02_cleaning_features.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_clustering_validation.ipynb
│   └── 05_demographic_model.ipynb
├── reports/
│   └── figures/
│       ├── demographic_model_confusion_matrix.png
│       ├── dimension_scores_by_stress_group.png
│       ├── item_correlation_heatmap.png
│       ├── kmeans_k_selection.png
│       ├── likert_distributions.png
│       ├── scores_by_age_and_stage.png
│       ├── scores_by_gender.png
│       ├── scree_plot.png
│       └── stress_group_by_gender.png
├── src/
│   ├── data_loader.py
│   ├── insights.py
│   └── scoring.py
├── tests/
│   ├── test_insights.py
│   └── test_scoring.py
├── README.md
├── requirements-dev.txt
└── requirements.txt