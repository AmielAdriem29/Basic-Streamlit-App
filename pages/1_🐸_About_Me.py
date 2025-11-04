import streamlit as st

st.markdown("""
    <style>
    /* Green theme styling */
    h1, h2, h3 {
        color: #9DEB00 !important;
    }

    /* Info boxes with green theme */
    div[data-testid="stAlert"] {
        background-color: #F0F9E6 !important;
        border-left: 4px solid #AAFF01 !important;
    }

    /* Tabs styling */
    button[data-baseweb="tab"] {
        color: #9DEB00 !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        border-bottom-color: #AAFF01 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🐸 About Me")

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
            {text}
        </div>
    """, unsafe_allow_html=True)

def green_progress(value, text="", height=20):
    """
    Create a custom green progress bar
    value: 0.0 to 1.0 (e.g., 0.75 for 75%)
    text: Optional text to display
    height: Height in pixels
    """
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


tab1, tab2, tab3, tab4 = st.tabs(["My Story", "Education", "Goals", "Interests"])

with tab1:
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("## How I Got Here")
        st.write("""
        Let me be real for a second– I did not start computer science because I had some grand passion 
        for programming. I chose it because it seemed like it had good money, and that there would be 
        less math than my second choice, which was civil engineering. Spoiler alert: there's still plenty of math T^T

        But you know what? I'm in my third year now, and I'm still here. That's something, right?

        At first, coding felt like trying to reading a foreign language like Mandarin. But as time passes, things slowly started to click. There's something satisfying about making something work after hours of debugging,
        or seeing your website actually look the way you imagined it.
        """)

        st.markdown("### 💭 My Current Mindset")
        green_info("""
        "I may not have everything figured out yet, but I'm learning. And that's enough for now."

        I want to finish my academic journey strong, even if I'm still figuring out exactly where 
        I'm heading. Some days are hard, some days are exciting. But I'm here, and I'm trying.
        """)

    with col2:
        st.markdown("### 📍 Quick Facts")
        st.write("**School:** CIT-U")
        st.write("**Year:** 3rd Year")
        st.write("**Course:** BS Computer Science")
        st.write("**Location:** Cebu, Philippines")

with tab2:
    st.markdown("## 🎓 Educational Background")
    
    with st.expander("🎓 Ballen National High School (2017-2021)", expanded=False):
        st.write("**Final Grade:** 92.1")
        st.write("**Rank:** With Honors")
        st.write("**Status:** Graduated!")
        green_progress(1, "100%")
        st.caption("100% of the journey completed")

    with st.expander("🎓 Tam Tim Bing Memorial College (2021-2023)", expanded=False):
        st.write("**Final Grade:** 94.4")
        st.write("**Rank:** With Honors")
        st.write("**Status:** Graduated!")
        green_progress(1, "100%")
        st.caption("100% of the journey completed")

    with st.expander("🎓 BS Computer Science - CIT-U (2023-Present)", expanded=True):
        st.write("**Current Year:** 3rd Year")
        st.write("**GWA:** 4.0/5.0")
        st.write("**Status:** Ongoing - staying strong!")
        green_progress(0.75, "75%")
        st.caption("75% of the journey completed")

with tab3:
    st.markdown("## 🎯 Goals & Aspirations")

    st.markdown("### 📌 Short-term Goals (This Academic Year)")
    st.write("✓ Finish third year with okay grades")
    st.write("✓ Start building personal projects outside of school")
    st.write("✓ Maybe join a hackathon?")
    st.write("✓ Improve my portfolio")
    st.write("✓ Learn more about modern web frameworks")

    st.markdown("### 🌟 Long-term Goals")
    st.write("✓ Graduate with a strong foundation in CS")
    st.write("✓ Become a confident full-stack developer")
    st.write("✓ Land a good internship then a good job")
    st.write("✓ Keep learning and growing")
    st.write("✓ Maybe contribute to open source someday")

    st.markdown("### 💪 What I'm Working On")
    green_info("Right now, I'm focusing on strengthening my foundations on web development!")

with tab4:
    st.markdown("## 🎯 Interests & Hobbies")

    interest_col1, interest_col2, interest_col3 = st.columns(3)

    with interest_col1:
            st.markdown("### 💻 Tech Interests")
            st.write("- Full-stack Web Development")
            st.write("- UI/UX Design")
            st.write("- Frontend frameworks")
            st.write("- Database design")
            st.write("- Learning about linux")

    with interest_col2:
            st.markdown("### 🎨 Creative Side")
            st.write("- Manga & Anime")
            st.write("- Web design")
            st.write("- Watching linux ricing tutorials")
            st.write("- Finding inspiration online")
            st.write("- Aesthetic design")

    with interest_col3:
            st.markdown("### 🧩 Personal")
            st.write("- Alternative & Rock Music")
            st.write("- Running and working out")
            st.write("- Reading (when not studying)")
            st.write("- Travelling to new places")
            st.write("- Trying new food")
