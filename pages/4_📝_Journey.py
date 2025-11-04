import streamlit as st

st.markdown("""
    <style>
    h1, h2, h3 {
        color: #9DEB00 !important;
    }

    div[data-testid="stAlert"] {
        background-color: #F0F9E6 !important;
        border-left: 4px solid #AAFF01 !important;
    }

    button[data-baseweb="tab"] {
        color: #9DEB00 !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        border-bottom-color: #AAFF01 !important;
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
        {text}
        </div>
    """, unsafe_allow_html=True)

st.title("📝 My CS Journey")

st.write("The ups, downs, and everything in between. Here's my honest story so far.")

st.subheader("📅 Timeline")

with st.expander("🌟 1st Year (2023) - The Beginning", expanded=True):
    st.write("""
    **The Reality Check**

    Started CS thinking it would be easy money and less math. Boy, was I wrong! 😅

    - Struggled with programming logic throughout the academic year
    - C programming felt like learning an alien language
    - Made my first "Hello World" (rite of passage for all programmers!)
    - Slowly started understanding variables, loops, and conditions
    - Made some good friends who were in the same boat

    **Biggest Challenge:** Writing code on paper for quizzes/exams :'>

    **Biggest Win:** Finally making my first working program!
    """)

with st.expander("🌸 2nd Year (2024) - Finding My Footing"):
    st.write("""
    **Getting More Comfortable**

    Things started clicking! Not everything, but more than before.

    - Learned Java and OOP (made more sense than I expected)
    - First taste of web development (HTML, CSS, JavaScript)
    - Discovered I actually enjoy making things look good (frontend!)
    - Started the HOUNDS project - my first full-stack experience
    - Data structures were tough but doable

    **Biggest Challenge:** Balancing all the coursework

    **Biggest Win:** Seeing my first web page come to life
    """)

with st.expander("✨ 3rd Year (2024-Present) - Still Going Strong"):
    st.write("""
    **The Journey Continues**

    Currently in third year and honestly? I'm proud I'm still here.

    - Completed Wildcats Marketplace - learned so much about React!
    - Built Project WOU game - game dev is HARD but fun
    - Starting to think seriously about what comes after graduation
    - Considering full-stack development as my path
    - Trying to build things outside of school requirements

    **Current Challenge:** Finding motivation for personal projects

    **Current Win:** Feeling more confident in my abilities
    """)

st.markdown("---")

st.subheader("💭 Reflections")

reflection_col1, reflection_col2 = st.columns(2)

with reflection_col1:
    st.markdown("#### 👧 What I've Learned About Myself")
    st.write("""
    - I can work better under pressure
    - I actually enjoy the problem-solving aspect
    - Frontend development makes me happy
    - I work better alone than in groups
    - I can learn anything if I give it time
    - It's okay to not have everything figured out
    """)

with reflection_col2:
    st.markdown("#### 🎯 What I Want to Work On")
    st.write("""
    - Being more proactive with side projects
    - Not comparing myself to others
    - Asking for help when stuck
    - Contributing to the developer community
    - Building a consistent coding habit
    - Maybe joining a hackathon (scary but exciting!)
    """)

st.markdown("---")

# Lessons learned
st.subheader("📚 Lessons Learned")

green_info("1. Progress isn't linear - Some days you'll feel like a genius, other days you'll struggle with basics. Both are okay.")

green_info("2. Comparison is the thief of joy - There will always be someone who started coding at 12. Focus on your own journey.")

green_info("3. Projects teach more than tutorials - Getting your hands dirty with actual projects is where real learning happens.")

green_info("4. It's okay to not know - You don't need to know everything. You just need to know how to learn.")

green_info  ("5. Community matters - Having classmates and friends who understand the struggle makes everything better.")
