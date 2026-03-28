import streamlit as st
import sys, os, time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.crew import build_crew
from src.tools.market_tool import MarketResearchTool


def stream_text(text, placeholder, delay=0.01):
    output = ""
    for char in text:
        output += char
        placeholder.markdown(output)
        time.sleep(delay)


def split_sections(text):
    sections = {
        "analysis": "",
        "investigation": "",
        "report": ""
    }

    if "### ANALYSIS ###" in text:
        sections["analysis"] = text.split("### ANALYSIS ###")[-1]

    if "### INVESTIGATION ###" in text:
        sections["investigation"] = text.split("### INVESTIGATION ###")[-1]

    if "### REPORT ###" in text:
        sections["report"] = text.split("### REPORT ###")[-1]

    return sections


# Page config
st.set_page_config(page_title="AI Market Research Crew", layout="wide")

# Header
st.title("🏙️ AI Market Research Crew")
st.markdown("Research → Analyze → Investigate → Report")

# Sidebar
st.sidebar.header("⚙️ Settings")
model = st.sidebar.selectbox("Model", ["Groq", "OpenAI"])
save_report = st.sidebar.checkbox("Save Report")

# Input
research_query = st.text_area(
    "🔍 Enter Research Query",
    placeholder="Best areas to invest in Bangalore real estate in 2026"
)

# Run button
if st.button("Run Market Research"):

    if not research_query.strip():
        st.warning("Please enter a research query")
        st.stop()

    st.subheader("⚙️ Agent Execution")

    analysis_box = st.empty()
    investigation_box = st.empty()
    report_box = st.empty()

    with st.spinner("Running research agents... ⏳"):
        crew = build_crew(research_query)
        result = crew.kickoff()

    output_text = result.raw
    sections = split_sections(output_text)

    # 📊 Analyst Output
    st.markdown("### 📊 Market Analysis")
    stream_text(sections["analysis"] or output_text, analysis_box)

    # 🔍 Investigator Output
    st.markdown("### 🔍 Trend Investigation")
    stream_text(sections["investigation"] or "No investigation output", investigation_box)

    # 📄 Final Report
    st.markdown("### 📄 Final Report")
    stream_text(sections["report"] or "No report generated", report_box)

    # Tabs
    tab1, tab2, tab3 = st.tabs(
        ["📄 Report", "🧠 Full Output", "💾 Save"]
    )

    # 📄 Report Tab
    with tab1:
        st.subheader("Market Research Report")
        st.text(sections["report"] or output_text)

    # 🧠 Full Output
    with tab2:
        st.subheader("Agent Output")
        st.text(output_text)

    # 💾 Save Report
    with tab3:
        if sections["report"] or output_text:
            if save_report:
                tool = MarketResearchTool()
                result = tool._run(report_content=sections["report"] or output_text)

                st.success("Report Saved ✅")
                st.text(result)
            else:
                st.info("Enable report saving from sidebar")
        else:
            st.warning("No report to save")