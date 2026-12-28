import streamlit as st


def apply_sage_theme():
    st.markdown(
        """
        <style>
        /* Main workspace */
        [data-testid="stAppViewContainer"] {
            background-color: #EAF1E9;
        }

        [data-testid="stMain"] {
            background-color: transparent;
        }

        [data-testid="stMainBlockContainer"] {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1400px;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #173B2B;
        }

        [data-testid="stSidebar"] * {
            color: #F3F8F3;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label {
            color: #F3F8F3;
        }

        /* Headings */
        h1, h2, h3 {
            color: #244B36 !important;
        }

        p, label, .stMarkdown {
            color: #35483B;
        }

        /* Content cards */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF;
            border: 1px solid #D7E4D8;
            border-radius: 14px;
            padding: 14px;
        }

        /* Metrics */
        [data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #D7E4D8;
            border-radius: 12px;
            padding: 16px;
        }

        [data-testid="stMetricLabel"] {
            color: #58715E !important;
        }

        [data-testid="stMetricValue"] {
            color: #244B36 !important;
            font-weight: 700;
        }

        /* Buttons */
        .stButton > button,
        .stDownloadButton > button {
            background-color: #3D9666;
            color: white;
            border: none;
            border-radius: 9px;
            padding: 0.55rem 1.2rem;
            font-weight: 600;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover {
            background-color: #28784D;
            color: white;
            border: none;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 12px;
        }

        .stTabs [data-baseweb="tab"] {
            color: #355A40;
            font-weight: 600;
        }

        .stTabs [aria-selected="true"] {
            color: #28784D !important;
        }

        /* Inputs */
        input, textarea {
            border-radius: 8px !important;
        }

        /* Dataframes */
        [data-testid="stDataFrame"] {
            border: 1px solid #D7E4D8;
            border-radius: 10px;
        }

        /* Alerts */
        [data-testid="stAlert"] {
            border-radius: 10px;
        }

        /* Dividers */
        hr {
            border-color: #D5E2D6;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def page_intro(title, description, eyebrow="BANG L A P U L S E"):
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(120deg, #FFFFFF, #F1F7F0);
            border: 1px solid #D7E4D8;
            border-radius: 16px;
            padding: 24px 28px;
            margin-bottom: 22px;
        ">
            <div style="
                color: #3D9666;
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 2px;
                margin-bottom: 8px;
            ">
                {eyebrow}
            </div>
            <div style="
                color: #244B36;
                font-size: 30px;
                font-weight: 750;
                margin-bottom: 8px;
            ">
                {title}
            </div>
            <div style="
                color: #58715E;
                font-size: 15px;
            ">
                {description}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def style_chart(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            color="#35483B",
            size=12
        ),
        title_font=dict(
            color="#244B36",
            size=17
        ),
        margin=dict(l=20, r=20, t=55, b=30),
        legend_title_font=dict(color="#244B36"),
        xaxis=dict(
            showgrid=False,
            linecolor="#D7E4D8",
            title_font=dict(color="#355A40")
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#E8EFE8",
            linecolor="#D7E4D8",
            title_font=dict(color="#355A40")
        )
    )

    return fig