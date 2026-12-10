# Validation record

- Original CSV byte-for-byte equality against the downloaded Kaggle archive: passed.
- Dataset schema, missing salary semantics, model predictions, unseen-category handling, training-only scaler, regression metric recomputation and recommendation rules: passed.
- Streamlit AppTest: all nine pages, both classifiers, salary form, profile advice, empty explorer selection, boxplot, scatterplot and categorical chart passed.
- pytest: 6 passed; one upstream Seaborn/Matplotlib pending-deprecation warning.
- Jupyter notebook: all 17 code cells executed and saved without cell errors; explicit kernel cleanup completed successfully.
- Live server: homepage and /_stcore/health returned HTTP 200 on 127.0.0.1:8502.
- Correlation figure visually inspected for readable labels and annotation.

No blocking functional issues found. Full browser screenshot review and mobile visual testing were not performed. Screenshot placeholders are intentional. The weak salary model, historical sample limitations and uncalibrated probabilities are documented in the app and project report.
