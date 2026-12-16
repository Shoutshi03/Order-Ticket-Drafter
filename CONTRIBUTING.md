# Contributing

Thank you for your interest in contributing to **Order Ticket Drafter**!

## Getting Started

1. Fork the repository and clone your fork locally.
2. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

3. Run the test suite before making changes:

```bash
python -m unittest discover -s tests -v
```

## Guidelines

- Keep `prompt.py` and `schema.py` aligned with the structured-output contract (`Draft`).
- Never commit API keys, `.env` files, or customer PII.
- Add or update unit tests in `tests/` when changing prompt construction, sanitization, or schema validation.
- Update `evals/reply-assist.cases.json` when adding new evaluation scenarios.
