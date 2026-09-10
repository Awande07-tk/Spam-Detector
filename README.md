# Spam Detector

**Weighted keyword-based spam classification for SMS and Email messages, built with Python and regular expressions.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Text%20Classification-2E8B57)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

## Overview

This project implements a rule-based spam detector that scores SMS and Email messages against a library of weighted regex patterns covering common spam triggers — financial scams, urgency tactics, prize/freebie hooks, phishing attempts, adult content, loan offers, and more. Each message's matched patterns are summed into a spam score, which is compared against a configurable threshold to classify the message as spam or not.

Unlike a black-box classifier, every decision is **explainable**: the detector reports the total score and which threshold it was measured against, so a flagged message can be understood and audited rather than just labelled.

## How It Works

1. **Pattern library** — `KeywordSpamDetector` holds a list of `(regex_pattern, weight)` pairs grouped into categories:
   - Money & financial scams (e.g. earning claims, "double your income", debt consolidation)
   - Urgency & scarcity tactics (e.g. "act now", "limited time", "final notice")
   - Prizes, freebies & "too good to be true" offers (e.g. "you've won", "claim your prize")
   - Phishing & security scams (e.g. "verify your account", "suspended", impersonation of IRS/FBI/Social Security)
   - Adult content & pharmaceuticals
   - Loan & credit offers (e.g. "pre-approved", "no credit check")
   - Other common triggers (e.g. "call now", weight-loss and miracle-cure claims)
2. **Scoring** — `calculate_spam_score()` lowercases the message, runs every pattern against it, and sums `weight × number of matches` across all patterns.
3. **Classification** — `is_spam()` compares the score against a threshold (default `2`, configurable per detector instance).
4. **Explanation** — `explain_decision()` returns the total score alongside the classification, so results can be printed or logged with reasoning attached.
5. **Batch processing** — the script reads an Excel dataset, splits it into SMS and Email subsets by channel, and prints spam/non-spam messages with their scores for each channel separately.

## Project Structure

```
├── spam_detector.py        # KeywordSpamDetector class + batch processing script
├── messages_dataset.xlsx   # input dataset (Channel, Content columns)
└── README.md
```

## Requirements

```
pandas
openpyxl   # required by pandas to read .xlsx files
```

Install with:

```bash
pip install pandas openpyxl
```

## Dataset Format

The input Excel file must contain at least these two columns:

| Column | Description |
|---|---|
| `Channel` | Message source — `"SMS"` or `"Email"` |
| `Content` | The message text to be classified |

## Usage

Place your dataset as `messages_dataset.xlsx` in the project root, then run:

```bash
python spam_detector.py
```

This will print all SMS messages classified as spam, followed by SMS messages classified as not spam, then repeat the same breakdown for Email messages — each with its computed score and the threshold it was measured against.

### Using the detector directly

```python
from spam_detector import KeywordSpamDetector

detector = KeywordSpamDetector(threshold=3)

message = "Congratulations! You've WON a free prize. Click here to claim now!"
score = detector.calculate_spam_score(message)
is_spam = detector.is_spam(message)

explanation, flagged = detector.explain_decision(message)
print(explanation, flagged)
```

## Configuration

- **Threshold** — pass a custom `threshold` when constructing `KeywordSpamDetector(threshold=...)` to make classification more or less strict. The default in the class is `2`; the batch script instantiates its main detector with `threshold=3`.
- **Pattern weights** — each regex pattern carries its own weight reflecting how strong a spam signal it is (e.g. `viagra`/`cialis` at `3.0` vs. a generic `free` at `2.0`), so the library can be tuned or extended without changing the scoring logic.

## Notes & Limitations

- Pattern matching is case-insensitive and word-boundary based, but purely keyword-driven — it will not catch spam that avoids these specific trigger words/phrases, and may flag legitimate messages that happen to use them (e.g. a legitimate "loan" or "free" mention).
- Some patterns (e.g. currency mentions) are tuned with South African context in mind (`R` as a Rand amount indicator).
- This is a rule-based baseline rather than a trained statistical/ML model — useful as an interpretable first pass or a feature source for a larger pipeline, not a production-grade spam filter on its own.

## Author

**Awande Magwaza**
[LinkedIn](https://linkedin.com/in/awande-magwaza) · [GitHub](https://github.com/Awande07-tk)

## License

This project is licensed under the MIT License.
