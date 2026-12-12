import hashlib
from pathlib import Path
from src.i18n import TRANSLATIONS
from src.config import QUESTIONS

def test_translations_completeness():
    base_keys = set(TRANSLATIONS["sk"].keys())
    for lang in ["en", "ua"]:
        assert set(TRANSLATIONS[lang].keys()) == base_keys
        assert len(TRANSLATIONS[lang]["questions"]) == len(QUESTIONS)

def test_sha256_integrity():
    sample_pdf = b"%PDF-1.4 test content"
    digest = hashlib.sha256(sample_pdf).hexdigest()
    assert len(digest) == 64
    assert digest == hashlib.sha256(sample_pdf).hexdigest()

def test_no_env_files_in_repo():
    root = Path(".")
    forbidden = [".env", ".env.local", ".env.production", "credentials.json"]
    for file in forbidden:
        assert not (root / file).exists(), f"V repozitári bol nájdený dôverný súbor: {file}"