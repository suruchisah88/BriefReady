import io
import json
import importlib
import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import mm
import analyzer
importlib.reload(analyzer)
analyze_request = analyzer.analyze_request
build_markdown_brief = analyzer.build_markdown_brief
build_deliverables = analyzer.build_deliverables

st.set_page_config(page_title="BriefReady", page_icon="🧩", layout="wide")
st.title("🧩 BriefReady")
st.subheader("Turn vague project requests into clear, actionable briefs")
st.write("Convert an unclear client request into an evidence-based project brief, identify gaps, and prepare questions before development begins.")

with st.sidebar:
    st.header("About BriefReady")
    st.write("This MVP uses transparent, rule-based text analysis. Your request is processed in this app and is not sent to an external AI service.")
    st.caption("Always confirm requirements with the client.")

request_text = st.text_area(
    "Client's original request",
    placeholder="Example: I need a website for my small bakery. It should show our products and let customers contact us. Make it modern and finish soon.",
    height=180,
)

if st.button("Analyze request", type="primary", disabled=not request_text.strip()):
    st.session_state["briefready_result"] = analyze_request(request_text)
    st.session_state["briefready_original"] = request_text
    st.session_state["briefready_statuses"] = {}

result = st.session_state.get("briefready_result")
if result:
    st.divider()
    st.subheader("Request analysis")
    a, b, c = st.columns(3)
    a.metric("Stated details", len(result["confirmed"]))
    b.metric("Needs clarification", len(result["unclear"]))
    c.metric("Missing areas", len(result["missing"]))

    left, middle, right = st.columns(3)
    with left:
        st.markdown("#### ✅ Stated in the request")
        if result["confirmed"]:
            for item in result["confirmed"]:
                st.write(f"**{item['detail']}**")
                st.caption(f"Evidence: “{item['evidence']}”")
        else:
            st.info("No sufficiently specific details detected yet.")
    with middle:
        st.markdown("#### 🟡 Needs clarification")
        if result["unclear"]:
            for item in result["unclear"]:
                st.write(f"**{item['detail']}**")
                st.caption(item["reason"])
        else:
            st.success("No obvious vague phrases detected.")
    with right:
        st.markdown("#### ⬜ Missing information")
        if result["missing"]:
            for item in result["missing"]:
                st.write(f"• {item}")
        else:
            st.success("No common missing areas detected.")

    # Convert detected requirements into concrete, reviewable outputs.
    deliverables = build_deliverables(result)

    st.divider()
    st.subheader("Deliverables checklist")
    st.caption("Each item describes an expected output. Confirm its exact scope and acceptance conditions with the client.")
    for item in deliverables:
        st.markdown(f"**{item['requirement']}**")
        st.markdown(f"- [ ] {item['deliverable']}")
        st.markdown("**Acceptance criteria**")
        for criterion in item["acceptance_criteria"]:
            st.markdown(f"- [ ] {criterion}")
        if item["evidence"]:
            st.caption(f"Based on: “{item['evidence']}”")

    st.divider()
    st.subheader("Requirement review and client approval")
    st.caption("Choose a status for each missing area. These are review states, not automatically approved requirements.")
    statuses = {}
    for i, item in enumerate(result["missing"]):
        statuses[item] = st.selectbox(
            item,
            ["Pending client confirmation", "Confirmed by client", "Not applicable"],
            key=f"status_{i}",
        )
    st.session_state["briefready_statuses"] = statuses

    st.divider()
    st.subheader("Questions to ask the client")
    edited_questions = []
    for i, question in enumerate(result["questions"]):
        edited_questions.append(st.text_input(f"Question {i + 1}", value=question, key=f"q_{i}"))

    st.divider()
    st.subheader("Editable project brief")
    default_brief = build_markdown_brief(
        st.session_state["briefready_original"], result, edited_questions, statuses
    )
    checklist_section = "\n\n## 7. Deliverables checklist\n" + "\n".join(
        f"- [ ] **{item['requirement']}** — {item['deliverable']}\n"
        + "\n".join(f"  - [ ] Acceptance: {criterion}" for criterion in item["acceptance_criteria"])
        for item in deliverables
    )
    edited_brief = st.text_area(
        "Review and edit before sharing",
        value=default_brief + checklist_section,
        height=360,
    )

    st.markdown("**Copy your edited brief**")
    st.caption("Use the copy icon on the block below to copy the complete edited brief.")
    st.code(edited_brief, language=None)

    st.download_button(
        "Download project brief (.md)", data=edited_brief,
        file_name="briefready_project_brief.md", mime="text/markdown",
    )
    st.download_button(
        "Download analysis data (.json)",
        data=json.dumps(
            {"analysis": result, "requirement_status": statuses, "deliverables_checklist": deliverables},
            indent=2, ensure_ascii=False,
        ),
        file_name="briefready_analysis.json", mime="application/json",
    )

    # Build the PDF from the user's edited brief so PDF and Markdown exports match.
    from reportlab.platypus import KeepTogether
    from xml.sax.saxutils import escape

    pdf_buffer = io.BytesIO()
    pdf_doc = SimpleDocTemplate(
        pdf_buffer, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
        topMargin=16*mm, bottomMargin=16*mm,
    )
    styles = getSampleStyleSheet()
    story = [Paragraph("BriefReady — Project Brief", styles["Title"]), Spacer(1, 8)]

    for raw_line in edited_brief.splitlines():
        line = raw_line.strip()
        if not line:
            story.append(Spacer(1, 4))
            continue
        if line.startswith("# "):
            story.append(Paragraph(escape(line[2:]), styles["Title"]))
        elif line.startswith("## "):
            story.append(KeepTogether([
                Spacer(1, 5),
                Paragraph(escape(line[3:]), styles["Heading2"]),
            ]))
        elif line.startswith("### "):
            story.append(Paragraph(escape(line[4:]), styles["Heading3"]))
        elif line.startswith("- [ ] "):
            story.append(Paragraph("[ ] " + escape(line[6:]), styles["BodyText"]))
        elif line.startswith("- "):
            story.append(Paragraph("• " + escape(line[2:]), styles["BodyText"]))
        elif line.startswith("_") and line.endswith("_"):
            story.append(Paragraph("<i>" + escape(line[1:-1]) + "</i>", styles["Italic"]))
        else:
            safe_line = escape(line).replace("**", "")
            story.append(Paragraph(safe_line, styles["BodyText"]))

    pdf_doc.build(story)
    st.download_button(
        "Download polished project brief (.pdf)", data=pdf_buffer.getvalue(),
        file_name="BriefReady_Project_Brief.pdf", mime="application/pdf",
        type="primary",
    )

st.divider()
st.caption("BriefReady MVP • A planning aid. Client confirmation is required before treating requirements as final.")
