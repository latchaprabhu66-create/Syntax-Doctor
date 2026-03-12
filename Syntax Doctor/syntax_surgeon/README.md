# Syntax Surgeon

**AI-Powered Code Fixer & Conversational Assistant**

This project implements a local, privacy-preserving conversational code assistant focused on Python. It provides:

- Syntax validation using Python's AST module
- Automatic formatting with tools like Black and autopep8
- Natural language interaction via an offline language model (IBM Granite 3.3 2B Instruct)
- Explanations of errors and refactorings

## Getting Started

1. Create a Python virtual environment:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```
syntax_surgeon/
├── src/syntax_surgeon/    # Source code
├── tests/                 # Unit tests
├── notebooks/             # Demonstrations and experiments
├── README.md              # Project overview
├── requirements.txt       # External dependencies
```

## License

MIT
