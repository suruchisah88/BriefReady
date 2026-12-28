import re

VAGUE_TERMS = {
    "modern": "“Modern” can mean different visual styles.",
    "user-friendly": "The target users and expected ease of use are not specified.",
    "easy": "The expected user actions or level of simplicity are unclear.",
    "fast": "No measurable speed or response-time target is given.",
    "soon": "No exact deadline or milestone is stated.",
    "as soon as possible": "The deadline needs a specific date.",
    "best": "The success criteria for “best” are not defined.",
    "attractive": "The visual preferences or design references are missing.",
    "secure": "The required security expectations are not described.",
    "cheap": "No budget range or cost limit is specified.",
    "simple": "The expected scope of “simple” needs clarification.",
    "advanced": "The expected advanced capabilities are not listed.",
}

AREA_CHECKS = [
    ("Target users", ["user", "customer", "audience", "visitor", "student", "admin"]),
    ("Core features", ["feature", "function", "allow", "enable", "should", "must"]),
    ("Platform or device", ["website", "web app", "mobile app", "android", "ios", "desktop"]),
    ("Design or branding references", ["design", "colour", "color", "brand", "logo", "layout"]),
    ("Budget or resource limits", ["budget", "cost", "price", "₹", "$"]),
    ("Deadline or milestones", ["deadline", "date", "by ", "within", "week", "month"]),
    ("Success criteria", ["success", "measure", "metric", "goal", "target"]),
]

def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]

def analyze_request(text):
    original = text.strip()
    lower = original.lower()
    sentences = _sentences(original)

    unclear = []
    for term, reason in VAGUE_TERMS.items():
        if term in lower:
            unclear.append({"detail": term, "reason": reason})

    # Only label concrete, directly stated entities/actions as confirmed.
    confirmed = []
    patterns = [
        r"\b(?:website|web app|mobile app|android app|ios app|desktop app)\b",
        r"\b(?:login|sign up|payment|booking|search|dashboard|contact form|user profile)\b",
        r"\b(?:for|targeting)\s+(?:small businesses|students|teachers|customers|employees|business owners)\b",
    ]
    seen = set()
    for sentence in sentences:
        for pattern in patterns:
            for match in re.finditer(pattern, sentence, flags=re.IGNORECASE):
                phrase = match.group(0)
                key = phrase.lower()
                if key not in seen:
                    confirmed.append({"detail": phrase, "evidence": sentence})
                    seen.add(key)

    missing = []
    for area, keywords in AREA_CHECKS:
        if not any(word in lower for word in keywords):
            missing.append(area)

    questions = []
    if "Target users" in missing:
        questions.append("Who will use the product, and what are their main needs?")
    if "Core features" in missing:
        questions.append("What are the essential tasks or features the product must support?")
    if "Platform or device" in missing:
        questions.append("Should this be a website, mobile app, desktop app, or another format?")
    if "Design or branding references" in missing:
        questions.append("Do you have preferred colours, branding, examples, or design references?")
    if "Budget or resource limits" in missing:
        questions.append("What budget or resource limits should the project follow?")
    if "Deadline or milestones" in missing:
        questions.append("What is the required delivery date, and are there interim milestones?")
    if "Success criteria" in missing:
        questions.append("How will you decide that the completed project is successful?")
    for term in [t for t in VAGUE_TERMS if t in lower]:
        questions.append(f"What specifically do you mean by “{term}” in this project?")
    if not questions:
        questions.append("Can you confirm that the details above accurately represent your expectations?")

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "questions": questions,
    }

def build_markdown_brief(original, result, questions=None):
    questions = questions if questions is not None else result["questions"]
    confirmed_lines = [f"- {x['detail']} (source: {x['evidence']})" for x in result["confirmed"]]
    unclear_lines = [f"- {x['detail']}: {x['reason']}" for x in result["unclear"]]
    missing_lines = [f"- {x}" for x in result["missing"]]
    question_lines = [f"- {q}" for q in questions if q.strip()]

    return "\n".join([
        "# Project Brief — BriefReady",
        "",
        "## 1. Original client request",
        original,
        "",
        "## 2. Details stated in the request",
        *(confirmed_lines or ["- No sufficiently specific details detected."]),
        "",
        "## 3. Items needing clarification",
        *(unclear_lines or ["- No obvious vague phrases detected."]),
        "",
        "## 4. Missing information",
        *(missing_lines or ["- No common missing areas detected."]),
        "",
        "## 5. Questions for the client",
        *(question_lines or ["- No questions generated."]),
        "",
        "## 6. Approval",
        "- Client review required before scope, estimates, or implementation are finalized.",
        "",
        "_Generated by BriefReady MVP. Please verify all details with the client._",
    ])
