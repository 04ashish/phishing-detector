"""
app.py — Streamlit deployment of the phishing email detector.

Run locally:   streamlit run app.py
Deploy free:   push this folder to GitHub, then deploy on
               https://share.streamlit.io (Streamlit Community Cloud)
"""

import re
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from scipy import sparse

from preprocessing import clean_text
from features import sender_domain_suspicion

st.set_page_config(page_title="Divish AI — Phishing Detector", page_icon="🛡️", layout="centered")


@st.cache_resource
def load_artifacts():
    model = joblib.load("model.joblib")
    vectorizer = joblib.load("vectorizer.joblib")
    meta_cols = joblib.load("meta_cols.joblib")
    scaling_maxes = joblib.load("scaling_maxes.joblib")
    return model, vectorizer, meta_cols, scaling_maxes


model, vectorizer, meta_cols, scaling_maxes = load_artifacts()


def build_live_metadata(subject: str, body: str, sender_domain: str) -> pd.DataFrame:
    full_text = subject + " " + body
    num_urls = len(re.findall(r"http\S+|www\.\S+", full_text))
    has_ip_url = 1 if re.search(r"http\S*\d+\.\d+\.\d+\.\d+", full_text) else 0
    has_urgent = 1 if any(
        w in full_text.lower()
        for w in ["urgent", "immediately", "verify", "suspend", "final", "act now"]
    ) else 0
    has_attach = 1 if "attach" in body.lower() else 0
    domain_susp = sender_domain_suspicion(sender_domain)

    row = {
        "num_urls": num_urls,
        "has_ip_url": has_ip_url,
        "has_urgent_words": has_urgent,
        "has_attachment_mention": has_attach,
        "domain_suspicious": domain_susp,
        "subject_len": len(subject),
        "body_len": len(body),
        "exclaim_count": body.count("!"),
    }
    return pd.DataFrame([row])[meta_cols]


def predict(subject: str, body: str, sender_domain: str):
    full_text = subject + " " + body
    cleaned = clean_text(full_text)
    X_text = vectorizer.transform([cleaned])

    meta_df = build_live_metadata(subject, body, sender_domain)
    # scale using the EXACT column maxes captured at training time, so
    # inference-time features live on the same scale the model was fit on
    meta_scaled = meta_df.copy()
    for col in meta_scaled.columns:
        cap = scaling_maxes.get(col, 1)
        meta_scaled[col] = (meta_scaled[col] / cap).clip(0, 1)

    X_meta = sparse.csr_matrix(meta_scaled.values)
    X = sparse.hstack([X_text, X_meta]).tocsr()

    pred = model.predict(X)[0]
    proba = model.predict_proba(X)[0][1]  # probability of phishing
    return pred, proba


# ---------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------
st.title("🛡️ Divish AI — Phishing Email Detector")
st.caption("Real trained model: TF-IDF + metadata features → Logistic Regression (97% test accuracy)")

with st.form("email_form"):
    subject = st.text_input("Subject", "URGENT: Verify your account now")
    sender_domain = st.text_input("Sender domain", "secure-paypa1.com")
    body = st.text_area(
        "Email body",
        "Dear Customer, we detected unusual activity on your account. "
        "Click the link below to verify your details immediately: "
        "http://secure-paypa1.com/verify",
        height=180,
    )
    submitted = st.form_submit_button("Analyze Email")

if submitted:
    pred, proba = predict(subject, body, sender_domain)
    if pred == 1:
        st.error(f"⚠️ Likely PHISHING — confidence {proba:.1%}")
    else:
        st.success(f"✅ Likely LEGITIMATE — phishing confidence {proba:.1%}")

    st.progress(min(max(proba, 0.0), 1.0))
    with st.expander("Metadata features detected"):
        st.dataframe(build_live_metadata(subject, body, sender_domain))

st.divider()
st.caption("Model trained on a 1,000-email labeled dataset. See the project notebook for full methodology.")
