# BriefReady

**BriefReady** turns vague project requests into structured briefs by separating details explicitly stated in the request from vague wording and common missing information.

## MVP features

- Paste a client's original project request.
- Identify a small set of concrete details and show the source sentence as evidence.
- Flag common vague terms such as "modern", "fast", and "soon".
- Check for common missing areas: target users, core features, platform, design references, budget, deadline, and success criteria.
- Generate client clarification questions.
- Edit the questions and generated brief.
- Download the brief as Markdown and the analysis as JSON.

## Technology

- Python
- Streamlit
- Python regular expressions and transparent rule-based checks

## Run locally

1. Install Python 3.10 or newer.
2. Clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment:

   **Windows**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

5. Install dependencies and start the app:

   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Current scope and limitations

This is an early, rule-based MVP. It does not use a hosted language model, does not guarantee complete requirement extraction, and may miss details or flag terms that need no clarification. The generated brief is a starting point and must be reviewed with the client. Do not treat inferred or missing information as approved requirements.

## Planned Round 3 improvements

1. Improve evidence-based extraction and make uncertainty handling more reliable.
2. Add editable requirement status and a client approval checklist.
3. Improve export and presentation options, including a polished PDF output.
