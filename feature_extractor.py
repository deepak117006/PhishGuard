# feature_extractor.py
from urllib.parse import urlparse
import re
import datetime
import socket

def extract_features_from_url(url: str) -> dict:
    """
    Basic feature extractor returning the same columns used in dummy dataset.
    Add more features as needed.
    """
    parsed = urlparse(url)
    hostname = parsed.hostname or ""
    path = parsed.path or ""
    full = url

    url_length = len(full)
    https = 1 if parsed.scheme == "https" else 0
    num_dots = full.count(".")
    num_hyphens = full.count("-")
    num_at = full.count("@")

    # domain age: placeholder - 0 (unknown). Real impl: whois lookup to compute domain age.
    domain_age_days = 0

    features = {
        "url_length": url_length,
        "https": https,
        "num_dots": num_dots,
        "num_hyphens": num_hyphens,
        "num_at": num_at,
        # include domain_age_days if dataset/model expects it (set as 0 by default)
        # "domain_age_days": domain_age_days
    }
    return features
