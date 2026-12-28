import re

VAGUE_TERMS = {
    "as soon as possible": "The deadline needs a specific date.",
    "user-friendly": "The target users and expected ease of use are not specified.",
    "modern": "“Modern” can mean different visual styles.",
    "attractive": "The visual preferences or design references are missing.",
    "fast": "No measurable speed or response-time target is given.",
    "soon": "No exact deadline or milestone is stated.",
    "secure": "The required security expectations are not described.",
    "cheap": "No budget range or cost limit is specified.",
    "easy": "The expected user actions or level of simplicity are unclear.",
    "simple": "The expected scope of “simple” needs clarification.",
    "best": "The success criteria for “best” are not defined.",
    "advanced": "The expected advanced capabilities are not listed.",
}

AREA_CHECKS = [
    ("Target users", [r"\buser(?:s)?\b", r"\bcustomer(?:s)?\b", r"\baudien(?:ce|ces)\b", r"\bstudent(?:s)?\b", r"\bteacher(?:s)?\b", r"\badmin(?:istrator)?s?\b"]),
    ("Core features", [r"\bfeature(?:s)?\b", r"\bfunction(?:ality|s)?\b", r"\ballow\b", r"\benable\b", r"\bshould\b", r"\bmust\b"]),
    ("Platform or device", [r"\bwebsite\b", r"\bweb app\b", r"\bmobile app\b", r"\bandroid\b", r"\bios\b", r"\bdesktop\b"]),
    ("Design or branding references", [r"\bdesign\b", r"\bcolou?r\b", r"\bbrand(?:ing)?\b", r"\blogo\b", r"\blayout\b"]),
    ("Budget or resource limits", [r"\bbudget\b", r"\bcost\b", r"\bprice\b", r"₹", r"\$"]),
    ("Deadline or milestones", [r"\bdeadline\b", r"\bdue date\b", r"\bby\s+(?:\d|monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b", r"\bwithin\b", r"\bweeks?\b", r"\bmonths?\b"]),
    ("Success criteria", [r"\bsuccess\b", r"\bmeasure(?:ment)?\b", r"\bmetrics?\b", r"\bgoal\b", r"\btarget\b"]),
]

CONFIRMED_PATTERNS = [
    r"\b(?:website|web app|mobile app|android app|ios app|desktop app)\b",
    r"\b(?:login|sign up|payment|booking|search|dashboard|contact form|user profile)\b",
    r"\b(?:for|targeting)\s+(?:small businesses|students|teachers|customers|employees|business owners)\b",
]

def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]

def _contains_any(text, patterns):
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)

def analyze_request(text):
    original = text.strip()
    lower = original.lower()
    sentences = _sentences(original)

    unclear = []
    for term, reason in VAGUE_TERMS.items():
        if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", lower):
            unclear.append({"detail": term, "reason": reason})

    confirmed = []
    seen = set()
    for sentence in sentences:
        for pattern in CONFIRMED_PATTERNS:
            for match in re.finditer(pattern, sentence, flags=re.IGNORECASE):
                phrase = match.group(0)
                key = phrase.casefold()
                if key not in seen:
                    confirmed.append({"detail": phrase, "evidence": sentence})
                    seen.add(key)

    missing = [
        area for area, patterns in AREA_CHECKS
        if not _contains_any(lower, patterns)
    ]

    questions = []
    question_map = {
        "Target users": "Who will use the product, and what are their main needs?",
        "Core features": "What are the essential tasks or features the product must support?",
        "Platform or device": "Should this be a website, mobile app, desktop app, or another format?",
        "Design or branding references": "Do you have preferred colours, branding, examples, or design references?",
        "Budget or resource limits": "What budget or resource limits should the project follow?",
        "Deadline or milestones": "What is the required delivery date, and are there interim milestones?",
        "Success criteria": "How will you decide that the completed project is successful?",
    }
    questions.extend(question_map[area] for area in missing)
    for item in unclear:
        questions.append(f"What specifically do you mean by “{item['detail']}” in this project?")
    if not questions:
        questions.append("Can you confirm that the details above accurately represent your expectations?")

    return {"confirmed": confirmed, "unclear": unclear, "missing": missing, "questions": questions}

def build_markdown_brief(original, result, questions=None, statuses=None):
    questions = questions if questions is not None else result["questions"]
    statuses = statuses or {}
    confirmed_lines = [f"- {x['detail']} (source: {x['evidence']})" for x in result["confirmed"]]
    unclear_lines = [f"- {x['detail']}: {x['reason']}" for x in result["unclear"]]
    missing_lines = [f"- {x} — {statuses.get(x, 'Pending client confirmation')}" for x in result["missing"]]
    question_lines = [f"- {q}" for q in questions if q.strip()]
    return "\n".join([
        "# Project Brief — BriefReady", "", "## 1. Original client request", original, "",
        "## 2. Details stated in the request", *(confirmed_lines or ["- No sufficiently specific details detected."]), "",
        "## 3. Items needing clarification", *(unclear_lines or ["- No obvious vague phrases detected."]), "",
        "## 4. Missing information and status", *(missing_lines or ["- No common missing areas detected."]), "",
        "## 5. Questions for the client", *(question_lines or ["- No questions generated."]), "",
        "## 6. Approval", "- Client review required before scope, estimates, or implementation are finalized.", "",
        "_Generated by BriefReady. Please verify all details with the client._",
    ])
