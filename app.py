from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import time
import io

# ─────────────────────────────────────────────
# Page Config (must be first Streamlit call)
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="AI Research Summarizer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Custom CSS
# ─────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0a0f1e 0%, #0d1b2a 50%, #0a1628 100%);
    min-height: 100vh;
}

/* Hide default streamlit elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Hero header */
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    background: linear-gradient(135deg, #00d4ff, #7b61ff, #00ff88);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.2rem;
    line-height: 1.1;
}

.hero-subtitle {
    color: #8899aa;
    font-size: 1.05rem;
    font-weight: 300;
    letter-spacing: 0.02em;
    margin-bottom: 2rem;
}

.badge {
    display: inline-block;
    background: rgba(0, 212, 255, 0.1);
    border: 1px solid rgba(0, 212, 255, 0.3);
    color: #00d4ff;
    padding: 3px 12px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 500;
    letter-spacing: 0.05em;
    margin-right: 8px;
    margin-bottom: 1rem;
}

/* Cards */
.info-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 1rem;
}

.info-card h4 {
    font-family: 'Syne', sans-serif;
    color: #00d4ff;
    font-size: 0.85rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

.info-card p {
    color: #aabbcc;
    font-size: 0.9rem;
    line-height: 1.6;
    margin: 0;
}

/* Text area */
.stTextArea textarea {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(0, 212, 255, 0.2) !important;
    border-radius: 12px !important;
    color: #ddeeff !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    line-height: 1.7 !important;
    padding: 1rem !important;
}

.stTextArea textarea:focus {
    border-color: rgba(0, 212, 255, 0.6) !important;
    box-shadow: 0 0 0 3px rgba(0, 212, 255, 0.08) !important;
}

/* File uploader */
.stFileUploader {
    background: rgba(255,255,255,0.03) !important;
    border: 1px dashed rgba(0, 212, 255, 0.25) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #00d4ff, #7b61ff) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    padding: 0.7rem 2rem !important;
    letter-spacing: 0.03em !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(0, 212, 255, 0.35) !important;
}

/* Section headers in output */
.section-header {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #00d4ff;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    border-bottom: 1px solid rgba(0, 212, 255, 0.2);
    padding-bottom: 0.5rem;
    margin-top: 1.5rem;
    margin-bottom: 1rem;
}

/* Output container */
.output-box {
    background: rgba(0, 212, 255, 0.03);
    border: 1px solid rgba(0, 212, 255, 0.15);
    border-radius: 16px;
    padding: 1.5rem 2rem;
    color: #ccdde8;
    line-height: 1.8;
    font-size: 0.95rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(8, 14, 28, 0.95) !important;
    border-right: 1px solid rgba(255,255,255,0.06) !important;
}

section[data-testid="stSidebar"] .stMarkdown p {
    color: #8899aa;
    font-size: 0.85rem;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.03) !important;
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    color: #8899aa !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
}

.stTabs [aria-selected="true"] {
    background: rgba(0, 212, 255, 0.15) !important;
    color: #00d4ff !important;
}

/* Progress / spinner */
.stSpinner > div {
    border-color: #00d4ff !important;
}

/* Metrics */
.metric-box {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}

.metric-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    color: #00d4ff;
}

.metric-label {
    color: #667788;
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 0.2rem;
}

/* Divider */
hr {
    border-color: rgba(255,255,255,0.06) !important;
}

/* Select box */
.stSelectbox > div > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(0, 212, 255, 0.2) !important;
    border-radius: 10px !important;
    color: #ddeeff !important;
}

/* Success/error messages */
.stSuccess {
    background: rgba(0, 255, 136, 0.08) !important;
    border: 1px solid rgba(0, 255, 136, 0.25) !important;
    border-radius: 10px !important;
    color: #00ff88 !important;
}

.stError {
    background: rgba(255, 80, 80, 0.08) !important;
    border: 1px solid rgba(255, 80, 80, 0.25) !important;
    border-radius: 10px !important;
}

/* Label text */
label, .stTextArea label, .stFileUploader label {
    color: #8899aa !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.04em !important;
    text-transform: uppercase !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Import Graph
# ─────────────────────────────────────────────

try:
    from graph import graph
    GRAPH_LOADED = True
except Exception as e:
    GRAPH_LOADED = False
    GRAPH_ERROR = str(e)

# ─────────────────────────────────────────────
# Helper: Extract text from PDF
# ─────────────────────────────────────────────

def extract_text_from_pdf(uploaded_file):
    try:
        import pypdf
        reader = pypdf.PdfReader(io.BytesIO(uploaded_file.read()))
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except ImportError:
        try:
            import pdfplumber
            with pdfplumber.open(io.BytesIO(uploaded_file.read())) as pdf:
                text = ""
                for page in pdf.pages:
                    text += (page.extract_text() or "") + "\n"
            return text.strip()
        except Exception as e:
            return None
    except Exception as e:
        return None

# ─────────────────────────────────────────────
# Session State
# ─────────────────────────────────────────────

if "result" not in st.session_state:
    st.session_state.result = None
if "processing" not in st.session_state:
    st.session_state.processing = False
if "paper_text" not in st.session_state:
    st.session_state.paper_text = ""

# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style="padding: 1rem 0;">
        <div style="font-family: 'Syne', sans-serif; font-size: 1.1rem; font-weight: 700; color: #00d4ff; margin-bottom: 0.3rem;">⚙️ Settings</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div class="info-card">
        <h4>🤖 Model</h4>
        <p>llama-3.3-70b-versatile<br><span style="color:#667788; font-size:0.8rem;">via Groq API</span></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>📋 Pipeline Steps</h4>
        <p>
        1. Abstract Summary<br>
        2. Key Findings<br>
        3. Methodology<br>
        4. Contributions<br>
        5. Simplified View<br>
        6. Compile Output
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>💡 Tips</h4>
        <p>
        • Paste full paper text for best results<br>
        • PDF upload extracts text automatically<br>
        • Max ~12,000 characters processed<br>
        • Results take ~20-30 seconds
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div style="color: #445566; font-size: 0.75rem; text-align: center; line-height: 1.6;">
        AI Research Summarizer<br>
        UET Taxila — SE 2022<br>
        Maham · Ahmad · Ayesha
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Main Content
# ─────────────────────────────────────────────

# Hero
st.markdown("""
<div style="padding: 2rem 0 1rem 0;">
    <div class="hero-title">AI Research Paper<br>Summarization Agent</div>
    <div class="hero-subtitle">Powered by LangGraph · Groq · Llama 3.3 70B</div>
    <span class="badge">🔬 NLP</span>
    <span class="badge">⚡ Groq</span>
    <span class="badge">🕸️ LangGraph</span>
    <span class="badge">🐍 Python</span>
</div>
""", unsafe_allow_html=True)

# Check graph loaded
if not GRAPH_LOADED:
    st.error(f"⚠️ Failed to load graph: {GRAPH_ERROR}")
    st.info("Make sure your `.env` file has `GROQ_API_KEY=your_key_here`")
    st.stop()

st.markdown("---")

# Input tabs
tab1, tab2 = st.tabs(["📝 Paste Text", "📄 Upload PDF"])

paper_text = ""

with tab1:
    pasted = st.text_area(
        "Research Paper Text",
        height=280,
        placeholder="Paste your research paper content here...\n\nYou can paste the abstract, introduction, methods, results, and conclusion sections for best results.",
        key="paste_input"
    )
    if pasted:
        paper_text = pasted

with tab2:
    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
        help="Upload a research paper in PDF format"
    )
    if uploaded_file is not None:
        with st.spinner("Extracting text from PDF..."):
            extracted = extract_text_from_pdf(uploaded_file)
        if extracted:
            paper_text = extracted
            st.success(f"✅ Extracted {len(extracted):,} characters from PDF")
            with st.expander("Preview extracted text"):
                st.text(extracted[:1500] + "..." if len(extracted) > 1500 else extracted)
        else:
            st.error("❌ Could not extract text. Install pypdf: `pip install pypdf`")

st.markdown("")

# Word count
if paper_text:
    word_count = len(paper_text.split())
    char_count = len(paper_text)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""<div class="metric-box"><div class="metric-value">{word_count:,}</div><div class="metric-label">Words</div></div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="metric-box"><div class="metric-value">{char_count:,}</div><div class="metric-label">Characters</div></div>""", unsafe_allow_html=True)
    with col3:
        est_time = "~25 sec"
        st.markdown(f"""<div class="metric-box"><div class="metric-value">{est_time}</div><div class="metric-label">Est. Time</div></div>""", unsafe_allow_html=True)

st.markdown("")

# Analyze button
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    analyze_clicked = st.button("🔬 Analyze Research Paper", disabled=not bool(paper_text))

# ─────────────────────────────────────────────
# Processing
# ─────────────────────────────────────────────

if analyze_clicked and paper_text:
    st.markdown("---")

    # Progress display
    progress_placeholder = st.empty()
    status_placeholder = st.empty()

    steps = [
        ("📝", "Generating Summary..."),
        ("🔍", "Extracting Key Findings..."),
        ("⚙️", "Analyzing Methodology..."),
        ("🌟", "Identifying Contributions..."),
        ("💡", "Creating Simplified Explanation..."),
        ("📦", "Compiling Final Report..."),
    ]

    with progress_placeholder.container():
        progress_bar = st.progress(0)

    try:
        # Show step-by-step progress (visual only, actual processing below)
        for i, (icon, label) in enumerate(steps[:2]):
            status_placeholder.markdown(f"<div style='color:#00d4ff; font-family:Syne,sans-serif; font-size:0.95rem;'>{icon} {label}</div>", unsafe_allow_html=True)
            progress_bar.progress((i + 1) / len(steps))
            time.sleep(0.3)

        # Run the graph
        initial_state = {
            "paper_text": paper_text,
            "summary": "",
            "key_findings": "",
            "methodology": "",
            "contributions": "",
            "simplified": "",
            "final_output": "",
            "error": "",
        }

        # Simulate progress while processing
        import threading

        result_container = {}

        def run_graph():
            result_container["result"] = graph.invoke(initial_state)

        thread = threading.Thread(target=run_graph)
        thread.start()

        step_idx = 2
        while thread.is_alive():
            if step_idx < len(steps):
                icon, label = steps[step_idx]
                status_placeholder.markdown(
                    f"<div style='color:#00d4ff; font-family:Syne,sans-serif; font-size:0.95rem;'>{icon} {label}</div>",
                    unsafe_allow_html=True
                )
                progress_bar.progress((step_idx + 1) / len(steps))
                step_idx += 1
            time.sleep(4)

        thread.join()

        progress_bar.progress(1.0)
        status_placeholder.markdown("<div style='color:#00ff88; font-family:Syne,sans-serif; font-size:0.95rem;'>✅ Analysis Complete!</div>", unsafe_allow_html=True)
        time.sleep(0.5)

        result = result_container.get("result", {})
        st.session_state.result = result

    except Exception as e:
        progress_placeholder.empty()
        status_placeholder.empty()
        st.error(f"❌ Error during processing: {str(e)}")
        st.info("Check your GROQ_API_KEY in the .env file")
        st.stop()

    progress_placeholder.empty()
    status_placeholder.empty()

# ─────────────────────────────────────────────
# Display Results
# ─────────────────────────────────────────────

if st.session_state.result:
    result = st.session_state.result

    if result.get("error"):
        st.error(f"⚠️ Agent error: {result['error']}")
    else:
        st.markdown("---")
        st.markdown("""<div style="font-family:'Syne',sans-serif; font-size:1.4rem; font-weight:700; color:#ffffff; margin-bottom:1.5rem;">📊 Analysis Results</div>""", unsafe_allow_html=True)

        # Tabs for each section
        r1, r2, r3, r4, r5 = st.tabs(["📝 Summary", "🔍 Key Findings", "⚙️ Methodology", "🌟 Contributions", "💡 Simplified"])

        with r1:
            st.markdown(f"""<div class="output-box">{result.get('summary', 'Not available')}</div>""", unsafe_allow_html=True)

        with r2:
            st.markdown(f"""<div class="output-box">{result.get('key_findings', 'Not available').replace(chr(10), '<br>')}</div>""", unsafe_allow_html=True)

        with r3:
            st.markdown(f"""<div class="output-box">{result.get('methodology', 'Not available').replace(chr(10), '<br>')}</div>""", unsafe_allow_html=True)

        with r4:
            st.markdown(f"""<div class="output-box">{result.get('contributions', 'Not available').replace(chr(10), '<br>')}</div>""", unsafe_allow_html=True)

        with r5:
            st.markdown(f"""<div class="output-box">{result.get('simplified', 'Not available').replace(chr(10), '<br>')}</div>""", unsafe_allow_html=True)

        # Download full report
        st.markdown("")
        final_output = result.get("final_output", "")
        if final_output:
            st.download_button(
                label="⬇️ Download Full Report (.md)",
                data=final_output,
                file_name="research_summary.md",
                mime="text/markdown",
            )

        # Clear button
        if st.button("🗑️ Clear & Start Over"):
            st.session_state.result = None
            st.rerun()
