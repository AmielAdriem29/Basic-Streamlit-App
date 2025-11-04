import streamlit as st
import os

# Page configuration
st.set_page_config(
    page_title="Mitsuki Koga | Portfolio",
    page_icon="☘️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    /* Green theme styling */
    h1, h2, h3 {
        color: #9DEB00 !important;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #AAFF01 !important;
        text-align: left !important;
    }

    [data-testid="stSidebar"] .element-container {
        text-align: left !important;
    }

    div[data-testid="stAlert"] {
        background-color: #F0F9E6 !important;
        border-left: 4px solid #AAFF01 !important;
    }

    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(135deg, #AAFF01 0%, #88DD00 50%, #66BB00 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 20px 0;
        font-family: 'Arial Rounded MT Bold', sans-serif;
    }
    .sub-header {
        font-size: 1.3rem;
        text-align: center;
        color: #5A8000;
        margin-bottom: 30px;
        font-style: italic;
    }
    .stButton>button {
        border-radius: 20px;
        border: 2px solid #AAFF01;
        background: #0E4700;
        color: white;
        font-weight: bold;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #88DD00 0%, #66BB00 100%);
        border-color: #88DD00;
        color: white;
    }

    h2, h3 {
        text-align: center !important;
    }

    div[data-testid="stMetric"] {
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
    }

    div[data-testid="stMetric"] > div {
        display: flex;
        flex-direction: column;
        align-items: center;
    }

    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricValue"],
    div[data-testid="stMetricDelta"] {
        text-align: center !important;
    }

    img {
        display: block !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }

    div[data-testid="stImage"] {
        display: flex !important;
        justify-content: center !important;
    }

    .centered-content {
        text-align: center;
    }

    .footer-text {
        text-align: center;
        color: #5A8000;
    }
    </style>
""", unsafe_allow_html=True)

def green_info(text):
    st.markdown(f"""
        <div style="
            background-color: #F0F9E6;
            border-left: 4px solid #AAFF01;
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
            color: #2D5016;
        ">
            ℹ️ {text}
        </div>
    """, unsafe_allow_html=True)

def green_progress(value, text="", height=20):
    percentage = int(value * 100)

    st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, #F0F9E6 0%, #E6F5D6 100%);
            border-radius: 15px;
            padding: 3px;
            border: 2px solid #AAFF01;
            box-shadow: 0 2px 4px rgba(170, 255, 1, 0.2);
        ">
            <div style="
                background: linear-gradient(135deg, #AAFF01 0%, #88DD00 100%);
                width: {percentage}%;
                height: {height}px;
                border-radius: 12px;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #1A1A1A;
                font-weight: bold;
                font-size: 12px;
                transition: width 0.3s ease;
            ">
                {text if text else f'{percentage}%'}
            </div>
        </div>
    """, unsafe_allow_html=True)

st.sidebar.title("☘️ Mitsuki Koga")
st.sidebar.caption("CS Student @ CIT-U")
st.sidebar.markdown("---")
st.sidebar.subheader("📱 Connect")
st.sidebar.markdown("[![GitHub](https://img.shields.io/badge/GitHub%20%20%20%20-AAFF01?style=for-the-badge&logo=github&logoColor=1A1A1A)](https://github.com/mitsukikoga)")
st.sidebar.markdown("[![LinkedIn](https://img.shields.io/badge/LinkedIn-88DD00?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/mitsukikoga)")
st.sidebar.markdown("[![Email](https://img.shields.io/badge/Email%20%20%20%20%20%20%20-66BB00?style=for-the-badge&logo=gmail&logoColor=white)](mailto:mitsuki.koga@cit.edu)")

st.markdown('<h1 class="main-header">Mitsuki Koga</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Computer Science Student | Still Figuring Things Out ✨</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    col_img1, col_img2, col_img3 = st.columns([1, 2, 1])
    with col_img2:
        st.image(os.path.join(os.getcwd(), "static", "koga.jpg"), width=300)

    st.markdown("""
    <div style="text-align: justify; text-justify: inter-word;">
    <p style="margin-bottom: 1em;">
    Hi! I am Mitsuki, a third year Computer Science student at Cebu Institute of Technology - University.
    If I'm being honest, I made a decision to take up CS if only for the reason that it would be good money
    and less math than engineering. Turns out I was wrong about the math part 😅. However, I am still here!
    </p>

    <p style="margin-bottom: 1em;">
    I'm leaning towards full-stack web development, though I'm still
    exploring what really clicks with me. My goal? Finish my academic journey strong and figure out
    what kind of developer I want to be along the way.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    button_col1, button_col2 = st.columns(2)
    with button_col1:
        st.button("📄 View CV", use_container_width=True)
    with button_col2:
        st.button("💬 Say Hi!", use_container_width=True)

st.markdown("---")

st.subheader("📊 Where I'm At Right Now")
metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    st.metric("Current Year", "3rd", "↑ Senior Year")
with metric_col2:
    st.metric("GWA", "4.0/5.0", "doing alright!")
with metric_col3:
    st.metric("Completed Projects", "3", "all school projects")
with metric_col4:
    st.metric("Hackathons", "0", "perhaps next semester?")

st.markdown("---")

st.subheader("🎨 My Projects (So Far)")
project_col1, project_col2, project_col3 = st.columns(3)

with project_col1:
    if os.path.exists(os.path.join(os.getcwd(),"static","hounds.png")):
        col_a, col_b, col_c = st.columns([1, 2, 1])
        with col_b:
            st.image(os.path.join(os.getcwd(),"static","hounds.png"), use_container_width=True)
    st.markdown('<div class="centered-content"><strong>HOUNDS</strong></div>', unsafe_allow_html=True)
    st.markdown('<div class="centered-content"><small>Full-stack clothing store platform • School Project</small></div>', unsafe_allow_html=True)
    green_progress(1.0,"100%")

with project_col2:
    if os.path.exists(os.path.join(os.getcwd(),"static","wildcats.png")):
        col_a, col_b, col_c = st.columns([1, 2, 1])
        with col_b:
            st.image(os.path.join(os.getcwd(),"static","wildcats.png"), use_container_width=True)
    st.markdown('<div class="centered-content"><strong>Wildcats Marketplace</strong></div>', unsafe_allow_html=True)
    st.markdown('<div class="centered-content"><small>Online marketplace for CIT-U students</small></div>', unsafe_allow_html=True)
    green_progress(0.5,"50%")

with project_col3:
    if os.path.exists(os.path.join(os.getcwd(),"static","projectwou.png")):
        col_a, col_b, col_c = st.columns([1, 2, 1])
        with col_b:
            st.image(os.path.join(os.getcwd(),"static","projectwou.png"), use_container_width=True)
    st.markdown('<div class="centered-content"><strong>Project WOU</strong></div>', unsafe_allow_html=True)
    st.markdown('<div class="centered-content"><small>2D RPG Game made using Java</small></div>', unsafe_allow_html=True)
    green_progress(1.0,"100%")

st.markdown(" ")
green_info("💭 All of these are school projects, but hey, they taught me a lot! Working on building my own personal projects soon...")

st.markdown("---")
st.markdown('<p class="footer-text">© 2025 Amiel Joshua Penaflor | CS365</p>', unsafe_allow_html=True)