# BriefReady

**BriefReady** turns vague project requests into structured project briefs by separating explicitly stated details, vague wording, and missing information.

## Features

- Paste a client's original project request.
- Detect selected concrete details and show the exact source sentence as evidence.
- Flag common vague terms such as "modern", "fast", and "soon" using whole-phrase matching.
- Check for missing areas: target users, core features, platform, design references, budget, deadline, and success criteria.
- Generate editable clarification questions.
- Track missing requirement review states: pending, confirmed by client, or not applicable.
- Edit the generated project brief.
- Download the brief as Markdown or PDF.
- Download structured analysis and requirement statuses as JSON.

## Technology

- Python
- Streamlit
- Regular expressions and transparent rule-based checks
- ReportLab for PDF generation

## Run locally

1. Install Python 3.10 or newer.
2. Clone this repository and open a terminal in the project folder.
3. Create and activate a virtual environment:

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

4. Install dependencies and run:

   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Implementation approach

The analyzer uses phrase-boundary matching for vague terms, evidence snippets from the original request for selected concrete details, and pattern-based checks for common project information. The Streamlit interface displays the analysis, allows the user to edit client questions and the brief, tracks review states, and generates Markdown, JSON, and PDF downloads.

## Limitations

This is a rule-based MVP, not a full AI language model. It may miss requirements or flag wording that a client considers sufficiently clear. Evidence snippets show where a detected phrase appeared; they do not prove that the requirement is complete or approved. A human must review the brief with the client before implementation.

## Next improvements

1. Expand requirement extraction and test it against a wider set of realistic project requests.
2. Add a shareable client review/approval workflow.
3. Improve report styling and support more export formats.
