# SCI Text Features

**Turn text into numbers without sending the text anywhere.**

This small, dependency-free Python module converts a string into a fixed-length vector of hashed word counts. It is an initial lexical baseline for the Scientific Dashboard: a predictable numerical representation that can be used in exploratory comparisons or as input to later analysis.

## Quick start

Python 3.12 is the tested runtime. No packages, API keys, or model downloads are required.

```bash
git clone https://github.com/shokoofe-akbari/sci-text-features.git
cd sci-text-features
echo "cell cell neuron" | python text_features.py --dimensions 8
```

The example returns a JSON object with the following fields (formatted here for readability):

```json
{
  "schema_version": "1.0",
  "method": "hashed_word_counts",
  "parameters": {"dimensions": 8},
  "token_count": 3,
  "features": [0, 0, 0, 1, 0, 2, 0, 0],
  "warnings": ["Hash collisions are possible; counts are not semantic embeddings."]
}
```

The two occurrences of `cell` land in the same bin. The feature vector has eight entries and their sum is three, matching the token count. The default vector length is 128; valid sizes are 1 to 8192.

### Use it from Python

```python
from text_features import encode

result = encode("cell cell neuron", dimensions=8)
assert result["token_count"] == 3
assert len(result["features"]) == 8
assert sum(result["features"]) == 3
```

### How it works

1. Normalize Unicode text with NFKC and apply case folding.
2. Extract sequences of Unicode word characters, excluding underscores.
3. Hash each token using SHA-256, map the first eight hash bytes to a bin, and increment the count.
4. Return the vector along with a versioned method, dimensions, token count, and warning.

## What this representation can and cannot tell you

- The same text and dimensions produce the same vector; use the same dimensions across all rows in a dataset.
- Counts retain lexical frequency, not word order, meaning, context, or sentiment. Different tokens may share a bin.
- The CLI accepts text from standard input and processes at most 100,000 characters; the Python function does not impose that CLI limit.
- Processing is local, but hashed counts are not a guarantee of anonymity. Avoid sharing feature vectors derived from sensitive text without considering privacy.

This is not a semantic embedding model. A future semantic method would need to record its model name, version and license.

## Check the implementation

```bash
python -m unittest discover -v
```

The existing test covers case folding, Unicode token counts and the empty-input case.

## Project notes

Part of the Scientific Dashboard prototype. The initial implementation is AI-assisted; automated tests are separate from authored contributions.
