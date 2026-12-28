import streamlit as st
from research_crew import run_research

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔎",
    layout="wide",
)

st.title("🔎 AI Research Agent")
st.write(
    "Enter a research topic. A single AI agent will search the web with "
    "DuckDuckGo and prepare a structured report."
)

with st.sidebar:
    st.header("About")
    st.write("**LLM:** Groq — `openai/gpt-oss-120b`")
    st.write("**Agent framework:** CrewAI")
    st.write("**Search:** DuckDuckGo")
    st.caption("Research outputs can contain mistakes. Verify important claims using the linked sources.")

topic = st.text_area(
    "Research topic",
    placeholder="Example: How is artificial intelligence used in cybersecurity?",
    height=110,
)

col1, col2 = st.columns([1, 4])
with col1:
    run_button = st.button("Research topic", type="primary", use_container_width=True)

if run_button:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    elif not st.secrets.get("GROQ_API_KEY"):
        st.error("GROQ_API_KEY is missing. Add it in Streamlit Cloud → App settings → Secrets.")
    else:
        with st.spinner("The research agent is searching and writing your report..."):
            try:
                report = run_research(topic.strip(), st.secrets["GROQ_API_KEY"])
                st.session_state["latest_report"] = report
                st.session_state["latest_topic"] = topic.strip()
            except Exception as exc:
                st.error("The research could not be completed.")
                st.exception(exc)

if st.session_state.get("latest_report"):
    st.divider()
    st.subheader("Research report")
    st.caption(f"Topic: {st.session_state.get('latest_topic', '')}")
    report = st.session_state["latest_report"]
    st.markdown(report)
    st.download_button(
        "Download report as Markdown",
        data=report,
        file_name="research_report.md",
        mime="text/markdown",
    )
