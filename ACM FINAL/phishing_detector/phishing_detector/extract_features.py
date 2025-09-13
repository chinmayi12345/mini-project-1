import re
from urllib.parse import urlparse

def extract_features_from_url(url):
    features = []

    # 1. Check if the domain name contains suspicious patterns (e.g., facebook, paypal, etc.)
    features.append(1 if "facebook" in url else 0)
    
    # 2. Has HTTPS
    features.append(1 if url.startswith("https") else 0)

    # 3. Contains '@' symbol
    features.append(1 if "@" in url else 0)
    
    # 4. Length of URL is greater than 75 characters (long URL)
    features.append(1 if len(url) > 75 else 0)
    
    # 5. Contains 'login' or 'secure' in the URL
    features.append(1 if "login" in url or "secure" in url else 0)
    
    return features
