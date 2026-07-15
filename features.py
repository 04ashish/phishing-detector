"""
features.py
Feature engineering: TF-IDF vectorization of email text combined with
structural / metadata features (URL count, IP-based URL flag, urgency
keyword flag, attachment mention, sender-domain suspicion score).
"""

import re
import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.feature_extraction.text import TfidfVectorizer

SUSPICIOUS_TLDS = {".tk", ".xyz", ".ru", ".info", ".click", ".top"}


def sender_domain_suspicion(domain: str) -> int:
    """Heuristic metadata feature: flags IP-literal domains, suspicious
    TLDs, or domains with digit/letter look-alike substitution (e.g. paypa1)."""
    domain = str(domain).lower()
    if re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", domain):
        return 1
    if any(domain.endswith(tld) for tld in SUSPICIOUS_TLDS):
        return 1
    if re.search(r"[a-z]0|[a-z]1(?![a-z])", domain):  # letter+digit lookalikes
        return 1
    if domain.count(".") > 2:  # nested subdomain spoofing e.g. paypal.com.evil.co
        return 1
    return 0


def build_metadata_features(df: pd.DataFrame) -> pd.DataFrame:
    meta = pd.DataFrame()
    meta["num_urls"] = df["num_urls"]
    meta["has_ip_url"] = df["has_ip_url"]
    meta["has_urgent_words"] = df["has_urgent_words"]
    meta["has_attachment_mention"] = df["has_attachment_mention"]
    meta["domain_suspicious"] = df["sender_domain"].apply(sender_domain_suspicion)
    meta["subject_len"] = df["subject"].str.len()
    meta["body_len"] = df["body"].str.len()
    meta["exclaim_count"] = df["body"].str.count("!")
    return meta


def build_features(df: pd.DataFrame, cleaned_text_col: str, max_features: int = 1500):
    """Returns (X_combined_sparse, feature_names, fitted_vectorizer, meta_columns)."""
    vectorizer = TfidfVectorizer(max_features=max_features, ngram_range=(1, 2))
    X_text = vectorizer.fit_transform(df[cleaned_text_col])

    meta_df = build_metadata_features(df)
    # scale metadata to comparable range with TF-IDF (0-1ish) via simple max-scaling
    meta_scaled = meta_df / (meta_df.max().replace(0, 1))
    X_meta = sparse.csr_matrix(meta_scaled.values)

    X_combined = sparse.hstack([X_text, X_meta]).tocsr()
    feature_names = list(vectorizer.get_feature_names_out()) + list(meta_df.columns)
    return X_combined, feature_names, vectorizer, meta_df.columns.tolist()
