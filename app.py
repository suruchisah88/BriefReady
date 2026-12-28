import json
import streamlit as st
from analyzer import analyze_request, build_markdown_brief

st.set_page_config(page_title="BriefReady", page_icon="🧩", layout="wide")

st.title("🧩 BriefReady")
st.subheader("Turn vague project requests into clear, actionable briefs")
st.write("Paste a client's request. BriefReady separates stated information from uncertainty and suggests questions to clarify before work begins.")

with st.sidebar:
    st.header("About this MVP")
    st.write("This version uses transparent, rule-based text analysis. It does not send your request to an external AI service.")
    st.caption("Review every result with the client before treating it as final.")

request_text = st.text_area(
    "Client's original request",
    placeholder="Example: I need a website for my small bakery. It should show our products and let customers contact us. Make it modern and finish soon.",
    height=180,
)

if st.button("Analyze request", type="primary", disabled=not request_text.strip()):
    result = analyze_request(request_text)
    st.session_state["briefready_result"] = result
    st.session_state["briefready_original"] = request_text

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
                st.write(f"• {item['detail']}")
                st.caption(f"Evidence: “{item['evidence']}”")
        else:
            st.info("No sufficiently specific details detected yet.")

    with middle:
        st.markdown("#### 🟡 Needs clarification")
        if result["unclear"]:
            for item in result["unclear"]:
                st.write(f"• {item['detail']}")
                st.caption(f"Why: {item['reason']}")
        else:
            st.success("No obvious vague phrases detected.")

    with right:
        st.markdown("#### ⬜ Missing information")
        if result["missing"]:
            for item in result["missing"]:
                st.write(f"• {item}")
        else:
            st.success("No common missing areas detected.")

    st.divider()
    st.subheader("Questions to ask the client")
    edited_questions = []
    for i, question in enumerate(result["questions"]):
        edited_questions.append(st.text_input(f"Question {i + 1}", value=question, key=f"q_{i}"))

    st.divider()
    st.subheader("Editable project brief")
    default_brief = build_markdown_brief(
        st.session_state["briefready_original"], result, edited_questions
    )
    edited_brief = st.text_area("Review and edit before sharing", value=default_brief, height=360)
    st.download_button(
        "Download project brief (.md)",
        data=edited_brief,
        file_name="briefready_project_brief.md",
        mime="text/markdown",
    )
    st.download_button(
        "Download analysis data (.json)",
        data=json.dumps(result, indent=2, ensure_ascii=False),
        file_name="briefready_analysis.json",
        mime="application/json",
    )

st.divider()
st.caption("BriefReady MVP • Use as a planning aid, not as a substitute for client confirmation.")
