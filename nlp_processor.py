"""
PhoneFix AI - Natural Language Processing Pipeline
Syntactic Tokenization, WordNet Lemmatization, Lemmatized Token-Set Subset Matching, and Intent Classification.
"""

import re
from typing import Any, Dict, List, Set

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

from utils.helpers import load_assertions, load_symptoms


class NLPProcessor:
    """Processes user device failure complaints into verified symptom keys."""

    def __init__(self):
        # Ensure NLTK packages are accessible
        for pkg in ["punkt", "stopwords", "wordnet", "punkt_tab"]:
            try:
                nltk.data.find(f"tokenizers/{pkg}" if "punkt" in pkg else f"corpora/{pkg}")
            except LookupError:
                nltk.download(pkg, quiet=True)

        self.lemmatizer = WordNetLemmatizer()
        try:
            self.stop_words = set(stopwords.words("english"))
        except Exception:
            self.stop_words = {
                "i", "me", "my", "myself", "we", "our", "you", "your", "he", "she",
                "it", "they", "them", "what", "which", "who", "this", "that", "am",
                "is", "are", "was", "were", "be", "been", "have", "has", "had", "do",
                "does", "did", "a", "an", "the", "and", "but", "if", "or", "because",
                "as", "of", "at", "by", "for", "with", "about", "to", "from", "up",
                "down", "in", "out", "on", "off", "over", "under", "then"
            }
        # Retain critical technical negative qualifiers
        self.stop_words.discard("not")
        self.stop_words.discard("no")
        self.stop_words.discard("down")
        self.stop_words.discard("off")

        self.symptoms_db = load_symptoms()
        self.assertions_db = load_assertions()

    def normalize_text(self, text: str) -> str:
        """Cleans, lowercases, and removes punctuation from text."""
        cleaned = re.sub(r"[^\w\s-]", " ", text.lower().replace("'", ""))
        return " ".join(cleaned.split())

    def stem_tech_plural(self, word: str) -> str:
        """Stems common technology plural forms that WordNet might miss."""
        if word.endswith("ies") and len(word) > 4:
            return word[:-3] + "y"
        elif word.endswith("ses") and len(word) > 4:
            return word[:-2]
        elif word.endswith("s") and not word.endswith("ss") and len(word) > 3:
            return word[:-1]
        return word

    def tokenize_and_lemmatize(self, text: str) -> List[str]:
        """Normalizes, tokenizes, and applies dual noun/verb WordNet lemmatization."""
        norm = self.normalize_text(text)
        try:
            tokens = word_tokenize(norm)
        except Exception:
            tokens = norm.split()
        processed = []
        for t in tokens:
            if t not in self.stop_words and len(t) > 1:
                # Apply noun lemmatization, verb lemmatization, and plural stemmer
                try:
                    lemma_n = self.lemmatizer.lemmatize(t, pos="n")
                    lemma_v = self.lemmatizer.lemmatize(lemma_n, pos="v")
                except Exception:
                    lemma_v = t
                stemmed = self.stem_tech_plural(lemma_v)
                processed.append(stemmed)
        return processed

    def detect_intent(self, text: str) -> str:
        """Classifies user intent between diagnostic triage and technical specification inquiry."""
        t_low = text.lower().strip()
        inquiry_patterns = [
            r"^what\s+(is|are)\s+",
            r"^explain\s+",
            r"^define\s+",
            r"^tell\s+me\s+about\s+",
            r"^how\s+does\s+.*\s+work",
            r"^what\s+does\s+.*\s+mean",
        ]
        for pat in inquiry_patterns:
            if re.search(pat, t_low):
                return "EXPLAIN_CONCEPT"
        return "DIAGNOSE_ISSUE"

    def search_knowledge_base_concept(self, query: str) -> Dict[str, Any]:
        """Searches the 300 technical hardware assertions for concept explanations."""
        clean_q = re.sub(r"^(what\s+is|what\s+are|explain|define|tell\s+me\s+about)\s+", "", query.lower()).strip()
        tokens = [t for t in self.tokenize_and_lemmatize(clean_q) if t not in ["concept", "component", "hardware"]]

        matching_assertions = []
        for a in self.assertions_db:
            subj_tokens = set(self.tokenize_and_lemmatize(a["subject"]))
            fact_tokens = set(self.tokenize_and_lemmatize(a["fact"]))

            # Match on subject overlap or high-relevance fact overlap
            if any(t in subj_tokens for t in tokens) or (len(tokens) >= 2 and all(t in fact_tokens for t in tokens)):
                matching_assertions.append(a)

        return {
            "query_subject": clean_q,
            "assertions": matching_assertions[:5],
            "total_matches": len(matching_assertions),
        }

    def extract_symptoms(self, text: str) -> Dict[str, Any]:
        """
        Extracts verified hardware/software symptom keys from user statement.
        Uses dual matching:
        1. Lemmatized Token-Set Subset Verification (handles intervening words like 'battery is draining fast')
        2. Direct regular expression scanning for tight multi-word phrases
        """
        extracted_keys: Set[str] = set()
        matched_details: List[Dict[str, Any]] = []

        user_norm = self.normalize_text(text)
        user_tokens = set(self.tokenize_and_lemmatize(text))

        for sym_key, sym_info in self.symptoms_db.items():
            keywords = sym_info.get("keywords", [])
            for kw in keywords:
                kw_norm = self.normalize_text(kw)

                # Strategy 1: Substring regex match with optional plural suffix
                regex_pat = r"\b" + re.escape(kw_norm) + r"(?:s|es)?\b"
                if re.search(regex_pat, user_norm):
                    extracted_keys.add(sym_key)
                    matched_details.append({
                        "symptom_key": sym_key,
                        "matched_phrase": kw,
                        "strategy": "exact_phrase_regex",
                        "category": sym_info.get("category", "General"),
                    })
                    break

                # Strategy 2: Lemmatized Token-Set Subset Verification
                kw_tokens = set(self.tokenize_and_lemmatize(kw))
                if kw_tokens and kw_tokens.issubset(user_tokens):
                    extracted_keys.add(sym_key)
                    matched_details.append({
                        "symptom_key": sym_key,
                        "matched_phrase": kw,
                        "strategy": "token_set_subset",
                        "category": sym_info.get("category", "General"),
                    })
                    break

        return {
            "raw_input": text,
            "normalized_tokens": list(user_tokens),
            "symptom_keys": sorted(list(extracted_keys)),
            "matches": matched_details,
            "symptoms_count": len(extracted_keys),
        }
