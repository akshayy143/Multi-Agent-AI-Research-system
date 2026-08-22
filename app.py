import traceback
from datetime import datetime

import streamlit as st

from pipeline import run_research_pipeline


# -------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------
st.set_page_config(
    page_title="ResearchFlow AI",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)


# -------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------
st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at 15% 5%, rgba(87, 110, 255, 0.18), transparent 30%),
                radial-gradient(circle at 85% 20%, rgba(0, 210, 180, 0.10), transparent 25%),
                #0b1020;
            color: #eef2ff;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #101935 0%, #0a1023 100%);
            border-right: 1px solid rgba(148, 163, 184, 0.15);
        }

        [data-testid="stSidebar"] * {
            color: #e2e8f0;
        }

        .hero-title {
            font-size: 3rem;
            font-weight: 800;
            letter-spacing: -0.06em;
            line-height: 1.05;
            margin-bottom: 0.4rem;
            background: linear-gradient(90deg, #a5b4fc, #67e8f9, #86efac);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero-subtitle {
            color: #aab6d3;
            font-size: 1.1rem;
            max-width: 850px;
            margin-bottom: 2rem;
        }

        .metric-card {
            padding: 1.1rem 1.2rem;
            border-radius: 16px;
            background: rgba(18, 27, 57, 0.72);
            border: 1px solid rgba(148, 163, 184, 0.18);
            min-height: 105px;
        }

        .metric-label {
            color: #94a3b8;
            font-size: 0.78rem;
            text-transform: uppercase;
            font-weight: 700;
            letter-spacing: 0.08em;
        }

        .metric-value {
            color: #f8fafc;
            font-size: 1.5rem;
            font-weight: 750;
            margin-top: 0.35rem;
        }

        .report-card {
            padding: 1.3rem;
            border-radius: 16px;
            background: rgba(16, 24, 50, 0.82);
            border: 1px solid rgba(148, 163, 184, 0.18);
        }

        .stButton > button {
            width: 100%;
            border: 0;
            border-radius: 12px;
            color: #06101e;
            background: linear-gradient(90deg, #67e8f9, #a5b4fc);
            font-weight: 800;
            padding: 0.7rem 1rem;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 10px 25px rgba(103, 232, 249, 0.2);
        }

        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div {
            background-color: rgba(15, 23, 42, 0.85);
            border-color: rgba(148, 163, 184, 0.3);
            color: #f8fafc;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 0.6rem;
        }

        .stTabs [data-baseweb="tab"] {
            height: 46px;
            border-radius: 10px;
            padding: 0 1rem;
            background: rgba(30, 41, 59, 0.45);
        }

        .stTabs [aria-selected="true"] {
            background: rgba(99, 102, 241, 0.28);
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------
# SESSION STATE
# -------------------------------------------------
if "latest_result" not in st.session_state:
    st.session_state.latest_result = None

if "latest_topic" not in st.session_state:
    st.session_state.latest_topic = ""

if "research_history" not in st.session_state:
    st.session_state.research_history = []


# -------------------------------------------------
# HELPER FUNCTIONS
# -------------------------------------------------
def make_markdown_report(topic: str, result: dict) -> str:
    """Convert the research pipeline output into a downloadable Markdown report."""

    created_at = datetime.now().strftime("%d %B %Y, %I:%M %p")

    return f"""# AI Research Report

**Topic:** {topic}  
**Generated:** {created_at}

---

## Final Report

{result.get("report", "No report was generated.")}

---

## Critic Review

{result.get("feedback", "No critic feedback was generated.")}

---

## Search Agent Output

{result.get("search_results", "No search output available.")}

---

## Reader / Scraper Agent Output

{result.get("scraped_content", "No scraped content available.")}
"""


def save_to_history(topic: str, result: dict) -> None:
    """Save only a limited number of research runs in browser session memory."""

    st.session_state.research_history.insert(
        0,
        {
            "topic": topic,
            "time": datetime.now().strftime("%I:%M %p"),
            "result": result,
        },
    )

    st.session_state.research_history = st.session_state.research_history[:8]


# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
with st.sidebar:
    st.markdown("## 🔎 ResearchFlow AI")
    st.caption("Multi-Agent Research Workspace")

    st.divider()

    st.markdown("### Agent workflow")

    st.markdown(
        """
        **1. Search Agent**  
        Finds recent and reliable web sources.

        **2. Reader Agent**  
        Selects relevant URLs and extracts deeper context.

        **3. Writer Chain**  
        Produces a structured research report.

        **4. Critic Chain**  
        Reviews the report for gaps and improvements.
        """
    )

    st.divider()

    st.markdown("### Recent research")

    if st.session_state.research_history:
        for index, item in enumerate(st.session_state.research_history):
            button_label = f"📄 {item['topic'][:27]}"

            if st.button(
                button_label,
                key=f"history_{index}",
                help=f"Open research run from {item['time']}",
            ):
                st.session_state.latest_topic = item["topic"]
                st.session_state.latest_result = item["result"]
                st.rerun()
    else:
        st.caption("Your completed research runs will appear here.")

    st.divider()

    if st.button("🗑️ Clear research history"):
        st.session_state.research_history = []
        st.session_state.latest_result = None
        st.session_state.latest_topic = ""
        st.rerun()


# -------------------------------------------------
# MAIN HEADER
# -------------------------------------------------
st.markdown('<div class="hero-title">ResearchFlow AI</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="hero-subtitle">
        A multi-agent research system powered by Mistral AI, Tavily Search,
        Beautiful Soup, LangChain, and LCEL pipelines. Enter a topic and let
        the agents search, read, write, and critique the research report.
    </div>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------
# INPUT AREA
# -------------------------------------------------
with st.form("research_form", clear_on_submit=False):
    topic = st.text_area(
        label="What would you like to research?",
        placeholder=(
            "Example: How are AI agents transforming software development in 2026?"
        ),
        value=st.session_state.latest_topic,
        height=120,
        max_chars=500,
    )

    col_left, col_right = st.columns([1, 3])

    with col_left:
        start_research = st.form_submit_button("🚀 Start research")

    with col_right:
        st.caption(
            "Tip: Be specific. Add a country, time period, company, technology, "
            "or comparison to receive better research."
        )


# -------------------------------------------------
# PIPELINE EXECUTION
# -------------------------------------------------
if start_research:
    cleaned_topic = topic.strip()

    if not cleaned_topic:
        st.warning("Please enter a research topic before starting.")
    else:
        st.session_state.latest_topic = cleaned_topic

        try:
            with st.status(
                "🤖 Multi-agent research pipeline is running...",
                expanded=True,
            ) as status:
                st.write("🔍 **Step 1/4:** Search Agent is collecting reliable sources...")
                st.write("📖 **Step 2/4:** Reader Agent is selecting and scraping relevant content...")
                st.write("✍️ **Step 3/4:** Writer Chain is preparing the research report...")
                st.write("🧠 **Step 4/4:** Critic Chain is reviewing report quality...")

                # This runs your existing pipeline.py function.
                result = run_research_pipeline(cleaned_topic)

                status.update(
                    label="✅ Research pipeline completed successfully!",
                    state="complete",
                    expanded=False,
                )

            st.session_state.latest_result = result
            save_to_history(cleaned_topic, result)

            st.success("Your multi-agent research report is ready.")

        except Exception as error:
            st.error("The research pipeline encountered an error.")
            st.exception(error)

            with st.expander("Show technical error details"):
                st.code(traceback.format_exc(), language="text")


# -------------------------------------------------
# RESULTS
# -------------------------------------------------
result = st.session_state.latest_result
current_topic = st.session_state.latest_topic

if result:
    st.divider()

    st.markdown(f"## Research results: `{current_topic}`")

    search_text = str(result.get("search_results", ""))
    scraped_text = str(result.get("scraped_content", ""))
    report_text = str(result.get("report", ""))
    feedback_text = str(result.get("feedback", ""))

    metric_1, metric_2, metric_3, metric_4 = st.columns(4)

    with metric_1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Search output</div>
                <div class="metric-value">{len(search_text):,} chars</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric_2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Scraped content</div>
                <div class="metric-value">{len(scraped_text):,} chars</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric_3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Final report</div>
                <div class="metric-value">{len(report_text):,} chars</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with metric_4:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-label">Pipeline status</div>
                <div class="metric-value">Complete</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    report_tab, sources_tab, reader_tab, critic_tab = st.tabs(
        [
            "📝 Final Report",
            "🔍 Search Agent",
            "📖 Reader Agent",
            "🧠 Critic Review",
        ]
    )

    with report_tab:
        st.markdown('<div class="report-card">', unsafe_allow_html=True)
        st.markdown(report_text)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        markdown_file = make_markdown_report(current_topic, result)

        st.download_button(
            label="⬇️ Download full report as Markdown",
            data=markdown_file,
            file_name="research_report.md",
            mime="text/markdown",
            use_container_width=False,
        )

    with sources_tab:
        st.caption("Raw output returned by the Search Agent.")
        st.code(search_text, language="text")

    with reader_tab:
        st.caption("Raw output returned by the Reader / Beautiful Soup Agent.")
        st.code(scraped_text, language="text")

    with critic_tab:
        st.markdown('<div class="report-card">', unsafe_allow_html=True)
        st.markdown(feedback_text)
        st.markdown("</div>", unsafe_allow_html=True)

else:
    st.markdown("<br>", unsafe_allow_html=True)

    st.info(
        "Enter a research topic above and click **Start research**. "
        "The completed report will appear here."
    )