"""Versioned hashed word counts; these are lexical features, not semantic embeddings."""
import argparse, hashlib, json, re, unicodedata

def encode(text, dimensions=128):
    if not 1 <= dimensions <= 8192:
        raise ValueError("dimensions must be between 1 and 8192")
    tokens = re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold())
    counts = [0] * dimensions
    for token in tokens:
        key = hashlib.sha256(token.encode("utf-8")).digest()[:8]
        counts[int.from_bytes(key, "big") % dimensions] += 1
    return {"schema_version": "1.0", "method": "hashed_word_counts",
            "parameters": {"dimensions": dimensions}, "token_count": len(tokens),
            "features": counts,
            "warnings": ["Hash collisions are possible; counts are not semantic embeddings."]}

if __name__ == "__main__":
    import sys
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dimensions", type=int, default=128)
    a = p.parse_args()
    print(json.dumps(encode(sys.stdin.read(100_001)[:100_000], a.dimensions)))
