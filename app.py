
import streamlit as st

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="BanglaPulse | Bangla Intelligence Platform",
    page_icon="🇧🇩",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# GLOBAL STYLING
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #F5F8F6;
    color: #172B24;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

section[data-testid="stSidebar"] {
    background-color: #10251E;
    border-right: 1px solid #244437;
}

section[data-testid="stSidebar"] > div {
    background-color: #10251E;
}

section[data-testid="stSidebar"] * {
    color: #E5F1EA;
}

.brand-title {
    font-size: 27px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.8px;
    margin-bottom: 4px;
}

.brand-accent {
    color: #4ADE80;
}

.brand-caption {
    font-size: 12px;
    color: #A7C4B3;
    line-height: 1.6;
    margin-bottom: 25px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background-color: transparent;
    border-radius: 9px;
    padding: 10px 12px;
    transition: 0.2s ease;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: #244437;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background-color: #176B45;
    border: 1px solid #35A66C;
}

h1 {
    color: #153D2C !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #1D4935 !important;
    font-weight: 700 !important;
}

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DDE9E1;
    border-radius: 13px;
    padding: 18px 20px;
    box-shadow: 0 2px 8px rgba(16, 37, 30, 0.04);
}

div[data-testid="stMetricLabel"] {
    color: #647B6D;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #176B45;
    font-weight: 800;
}

.stButton > button,
.stDownloadButton > button {
    background-color: #176B45;
    color: white;
    border: 1px solid #176B45;
    border-radius: 9px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #125638;
    color: white;
    border-color: #125638;
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #DDE9E1;
    border-radius: 10px;
}

hr {
    border-color: #DDE9E1;
}

a {
    color: #16834F !important;
}

.app-footer {
    text-align: center;
    color: #789084;
    font-size: 12px;
    padding: 25px 0 10px 0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.markdown("""
    <div class="brand-title">
        🇧🇩 Bangla<span class="brand-accent">Pulse</span>
    </div>
    <div class="brand-caption">
        AI-powered Bangla News & Digital Intelligence Platform
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption("MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "News Trends",
            "BanglaTruth",
            "BanglaSafe",
            "AI Insights"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
    <div style="
        background-color:#19372B;
        padding:14px;
        border-radius:10px;
        margin-top:20px;
    ">
        <div style="color:#4ADE80;font-weight:700;font-size:13px;">
            PROJECT STATUS
        </div>
        <div style="color:#E5F1EA;font-size:12px;margin-top:6px;">
            All four core modules operational
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# OVERVIEW
# ==================================================

if page == "Overview":

    st.title("BanglaPulse")

    st.subheader(
        "Understanding Bangla News and Digital Content with AI"
    )

    st.markdown("""
    BanglaPulse is an integrated machine-learning platform
    designed to explore Bangla news trends, identify potentially
    misleading information, and flag potentially harmful
    online content for human review.
    """)

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Core Modules", "4")

    with col2:
        st.metric("Classification Models", "2")

    with col3:
        st.metric("News Articles", "58,309")

    with col4:
        st.metric("Language", "Bangla")

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Explore BanglaPulse")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="
            background:white;
            border:1px solid #DDE9E1;
            border-left:5px solid #269B61;
            border-radius:12px;
            padding:22px;
            min-height:190px;
        ">
            <div style="font-size:25px;">📊</div>
            <h3 style="margin-bottom:8px;color:#176B45;">
                News Trends
            </h3>
            <p style="color:#60766A;font-size:14px;">
                Explore Bangla news categories, discover similar
                articles through machine-learning clustering,
                and analyze publication patterns over time.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background:white;
            border:1px solid #DDE9E1;
            border-left:5px solid #269B61;
            border-radius:12px;
            padding:22px;
            min-height:190px;
        ">
            <div style="font-size:25px;">🔎</div>
            <h3 style="margin-bottom:8px;color:#176B45;">
                BanglaTruth
            </h3>
            <p style="color:#60766A;font-size:14px;">
                Classify Bangla news text into FALSE, MISLEADING,
                and ALTERED categories for preliminary
                misinformation screening.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="
            background:white;
            border:1px solid #DDE9E1;
            border-left:5px solid #269B61;
            border-radius:12px;
            padding:22px;
            min-height:190px;
        ">
            <div style="font-size:25px;">🛡️</div>
            <h3 style="margin-bottom:8px;color:#176B45;">
                BanglaSafe
            </h3>
            <p style="color:#60766A;font-size:14px;">
                Identify potentially hateful Bangla content
                and flag it for human review.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background:white;
            border:1px solid #DDE9E1;
            border-left:5px solid #269B61;
            border-radius:12px;
            padding:22px;
            min-height:190px;
        ">
            <div style="font-size:25px;">✨</div>
            <h3 style="margin-bottom:8px;color:#176B45;">
                AI Insights
            </h3>
            <p style="color:#60766A;font-size:14px;">
                Generate AI-assisted analytical reports
                using statistics from all three core modules.
            </p>
            <span style="
                background:#E5F5EB;
                color:#176B45;
                padding:4px 9px;
                border-radius:20px;
                font-size:11px;
                font-weight:700;
            ">
                OPERATIONAL
            </span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.info(
        "BanglaPulse provides machine-learning predictions "
        "and analytical insights. It does not independently "
        "verify facts or make final moderation decisions."
    )


# ==================================================
# NEWS TRENDS
# ==================================================

elif page == "News Trends":

    from src.trends.interface import show_news_trends

    show_news_trends()


# ==================================================
# BANGLATRUTH
# ==================================================

elif page == "BanglaTruth":

    from src.truth.interface import show_banglatruth

    show_banglatruth()


# ==================================================
# BANGLASAFE
# ==================================================

elif page == "BanglaSafe":

    from src.safety.interface import show_banglasafe

    show_banglasafe()


# ==================================================
# AI INSIGHTS
# ==================================================

elif page == "AI Insights":

    from src.llm.interface import show_ai_insights

    show_ai_insights()


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="app-footer">
    BanglaPulse | AI-powered Bangla Digital Intelligence
    <br>
    Built with Python, Machine Learning and Streamlit
</div>
""", unsafe_allow_html=True)
