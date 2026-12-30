# BriefReady

**Turn unclear client requests into structured, reviewable project briefs.**

BriefReady is a Streamlit MVP for early-stage requirement clarification. It helps a developer or project team identify what a client has clearly requested, which phrases need clarification, and which important project decisions are still missing.

## Live demo

https://briefready-suruchi.streamlit.app/

## What it does

1. Paste a client's original project request.
2. Review detected requirements with the source sentence used as evidence.
3. Identify vague wording and missing project information.
4. Review and edit clarification questions for the client.
5. Track missing-information decisions as pending, confirmed, or not applicable.
6. Edit the generated project brief and deliverables checklist.
7. Export the final brief as Markdown or PDF, and export analysis data as JSON.

## Supported example project areas

The rule-based analyzer includes patterns and deliverable checks for common website and application requests, including:

- Business websites, product catalogues, ordering, carts, payments, and order management.
- Student and academic management workflows.
- College event management, event listings, registration, scheduling, venue management, check-in, and notifications.

The analyzer is designed to report only features it recognizes in the request. It should not be treated as a complete requirements engine.

## Technology

- **Python** — application logic
- **Streamlit** — interactive web interface
- **Regular expressions** — transparent, rule-based requirement and ambiguity detection
- **ReportLab** — PDF generation
- **JSON / Markdown** — structured data and portable project briefs

No external AI API is required. The app uses transparent, rule-based text analysis.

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

4. Install dependencies and start the app:

   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Hackathon demo flow

Use one realistic request and demonstrate the complete workflow:

1. Paste the college event management example.
2. Show the stated requirements and their evidence.
3. Point out vague terms and missing decisions such as event capacity, ticket pricing, and staff permissions.
4. Review the generated client questions.
5. Show the event-specific deliverables and acceptance criteria.
6. Edit the project brief and download the PDF or Markdown export.

For a quick second example, use a bakery website or online food delivery request to show that the tool is not limited to college events.

## Limitations

BriefReady is a **rule-based MVP, not a full AI language model**. It may miss requirements, misunderstand context, or flag wording that a client considers sufficiently clear. Detected evidence shows where a matching phrase appeared; it does not prove that a requirement is complete or approved. Generated deliverables and acceptance criteria are starting points and must be reviewed with the client before implementation.

## Before implementation

Always confirm scope, assumptions, budget, timeline, dependencies, permissions, and acceptance criteria with the client. BriefReady supports that conversation; it does not replace it.
