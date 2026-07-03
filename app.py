import streamlit as st
from pathlib import Path

from pipeline import run_pipeline

# -----------------------------------
# Page Configuration
# -----------------------------------

st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------------
# Sidebar
# -----------------------------------

st.sidebar.title("📚 About")

st.sidebar.markdown("""
## Multi-Agent Research System

### Features

- 🔍 Tavily Web Search
- 🌐 Multi-page Web Scraping
- 📝 AI Summarization
- ✍ AI Report Generation
- 🧐 AI Critic Review
- 📄 Markdown Export
- 📕 PDF Export

### Built Using

- LangChain
- LangGraph
- Google Gemini
- Tavily Search
- BeautifulSoup
- Streamlit
""")

# -----------------------------------
# Header
# -----------------------------------

st.title("🤖 AI Powered Multi-Agent Research Assistant")

st.caption(
    "Generate professional research reports using multiple AI agents, live web search, and AI-powered summarization."
)

st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric("AI Agents", "3")
col2.metric("Search Engine", "Tavily")
col3.metric("LLM", "Gemini")
col4.metric("Output", "MD + PDF")

st.divider()

# -----------------------------------
# Topic Input
# -----------------------------------

topic = st.text_input(
    "Enter Research Topic",
    placeholder="Example: Artificial Intelligence in Healthcare"
)
st.info(
    "💡 Try topics like:\n\n"
    "- Artificial Intelligence in Healthcare\n"
    "- Quantum Computing\n"
    "- Climate Change\n"
    "- Electric Vehicles\n"
    "- Future of Cybersecurity"
)

# -----------------------------------
# Generate Button
# -----------------------------------

if st.button("🚀 Generate Report", use_container_width=True):

    if not topic.strip():
        st.warning("Please enter a research topic.")
        st.stop()

    progress = st.progress(0)

    with st.spinner("Running Multi-Agent Research Pipeline..."):

        progress.progress(10)

        report, review = run_pipeline(topic)

        progress.progress(100)


    st.success("Research completed successfully!")

    # -----------------------------------
    # Tabs
    # -----------------------------------

    report_tab, review_tab = st.tabs(
        [
            "📄 Research Report",
            "🧐 Critic Review"
        ]
    )

    with report_tab:
        st.markdown(report)

    with review_tab:
        st.markdown(review)

    # -----------------------------------
    # Download Section
    # -----------------------------------

    report_folder = Path("reports")

    md_files = sorted(
        report_folder.glob("*.md"),
        reverse=True
    )

    pdf_files = sorted(
        report_folder.glob("*.pdf"),
        reverse=True
    )

   

    st.subheader("⬇ Download Reports")

    col1, col2 = st.columns(2)

    if md_files:

        latest_md = md_files[0]

        with open(latest_md, "r", encoding="utf8") as f:

            col1.download_button(
                label="⬇ Download Markdown",
                data=f.read(),
                file_name=latest_md.name,
                mime="text/markdown",
                use_container_width=True
            )

    if pdf_files:

        latest_pdf = pdf_files[0]

        with open(latest_pdf, "rb") as f:

            col2.download_button(
                label="📄 Download PDF",
                data=f.read(),
                file_name=latest_pdf.name,
                mime="application/pdf",
                use_container_width=True
            )
st.divider()
st.caption(
    "Built using LangChain • Gemini • Tavily • BeautifulSoup • Streamlit"
)