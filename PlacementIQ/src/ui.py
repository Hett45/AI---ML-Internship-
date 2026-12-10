"""Reusable presentation and profile controls."""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from .data_loader import NUMERIC, FEATURES, ROOT
from utils.helpers import LABELS

def profile_form(df, key, features=FEATURES):
    values = {}
    st.caption("Fields start with typical dataset values. Replace them with your own before submitting. SSC = secondary school; HSC = higher secondary school; MBA = postgraduate management degree.")
    with st.form(key):
        columns = st.columns(2)
        for i, col in enumerate(features):
            with columns[i % 2]:
                if col in NUMERIC:
                    values[col] = st.number_input(LABELS[col], min_value=0., max_value=100., value=float(df[col].median()), step=.5, help="Enter a percentage from 0 to 100. Your score is compared with historical student records.", key=f"{key}_{col}")
                else:
                    values[col] = st.selectbox(LABELS[col], sorted(df[col].unique()), key=f"{key}_{col}")
        submitted = st.form_submit_button("Analyze profile", type="primary")
    return pd.DataFrame([values]), submitted

def filter_data(df, prefix):
    out = df.copy()
    for column in ["status", "specialisation", "workex"]:
        selected = st.multiselect(column.replace("_", " ").title(), sorted(df[column].unique()), default=sorted(df[column].unique()), key=f"{prefix}_{column}")
        out = out[out[column].isin(selected)]
    return out

def chart(name, notes=None):
    path = ROOT / "outputs/charts" / f"{name}.png"
    if not path.exists():
        st.warning("This chart is unavailable. Run train.py to regenerate the analysis outputs.")
        return
    st.image(str(path), width="stretch")
    if notes and name in notes:
        st.caption(notes[name])

def range_warning(profile, reference):
    outside = [LABELS[c] for c in profile.columns if c in NUMERIC and not reference[c].min() <= profile.iloc[0][c] <= reference[c].max()]
    if outside:
        st.warning("Outside observed training ranges: " + ", ".join(outside) + ". This prediction extrapolates and is especially uncertain.")

def exploratory_chart(df, feature, kind, other):
    sns.set_theme(style="whitegrid", palette=["#679C37", "#7E879B"], rc={"figure.facecolor":"#F7F8FA", "axes.facecolor":"#F7F8FA"})
    fig, ax = plt.subplots(figsize=(9, 5))
    if kind == "Histogram":
        sns.histplot(data=df, x=feature, hue="status", bins=15, ax=ax)
    elif kind == "Boxplot":
        sns.boxplot(data=df, x="status", y=feature, ax=ax)
    elif kind == "Scatterplot":
        sns.scatterplot(data=df, x=feature, y=other, hue="status", ax=ax)
    else:
        sns.countplot(data=df, x=feature, hue="status", ax=ax)
    ax.set_title(f"{kind}: {LABELS.get(feature, feature)} • {len(df)} students")
    ax.tick_params(axis="x", rotation=15)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
