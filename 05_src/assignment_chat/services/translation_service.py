import requests

def translate_hi_to_en(text: str) -> str:
    """
    Public/free API translation (Hindi -> English) using MyMemory.
    Transforms output by returning a cleaned English string.
    """
    url = "https://api.mymemory.translated.net/get"
    params = {"q": text, "langpair": "hi|en"}

    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()

    translated = (data.get("responseData") or {}).get("translatedText", "")
    translated = " ".join(translated.split())  # normalize whitespace

    # Transformation step (not verbatim API response)
    return translated.strip()
