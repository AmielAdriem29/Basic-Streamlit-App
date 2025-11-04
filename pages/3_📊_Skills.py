import streamlit as st
import plotly.graph_objects as go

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

    div[data-testid="stSlider"] > div > div > div > div {
        background-color: #AAFF01 !important;
    }

    div[data-testid="stSlider"] > div > div > div {
        background-color: #2D5016 !important;
    }

    div[data-testid="stSlider"] [role="slider"] {
        background-color: #88DD00 !important;
        border: 2px solid #AAFF01 !important;
    }

    .next-up-box {
        background: linear-gradient(135deg, #F0F9E6 0%, #E6F5D6 100%);
        border-left: 4px solid #AAFF01;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        color: #2D5016;
        font-weight: 500;
        box-shadow: 0 2px 4px rgba(170, 255, 1, 0.15);
    }

    .next-up-box::before {
        content: "📌 ";
        font-size: 1.2em;
    }

    .growth-box {
        background: linear-gradient(135deg, #E8F9E0 0%, #D4F1C8 100%);
        border-left: 4px solid #88DD00;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        color: #1A4D00;
        font-weight: 500;
        box-shadow: 0 2px 4px rgba(136, 221, 0, 0.2);
    }

    .strength-box::before {
        content: "• ";
        color: #66BB00;
        font-weight: bold;
        font-size: 1.5em;
    }

    .strength-box {
        background: linear-gradient(135deg, #FFFEF0 0%, #FFF9D6 100%);
        border-left: 4px solid #FFD700;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        color: #5A5000;
        font-weight: 500;
        box-shadow: 0 2px 4px rgba(255, 215, 0, 0.15);
    }

    .growth-box::before {
        content: "• ";
        color: #DAA520;
        font-weight: bold;
        font-size: 1.5em;
    }
    </style>
""", unsafe_allow_html=True)

def green_progress(value, text="", height=20):
    percentage = int(value * 100)

    st.markdown(f"""
        <div style="
            background: #082B00;
            border-radius: 15px;
            padding: 3px;
            border: 2px solid #AAFF01;
            box-shadow: 0 2px 4px rgba(170, 255, 1, 0.2);
        ">
            <div style="
                background: #E5FFB2;
                width: {percentage}%;
                height: 45px;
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


st.title("📊 My Skills")

st.write("Here's what I've picked up so far in my journey. Still learning and improving every day!")

st.subheader("💪 Technical Skills")

skill_col1, skill_col2 = st.columns(2)

with skill_col1:
    st.markdown("#### 💻 Programming Languages")
    st.slider("JavaScript", 0, 100, 70, disabled=True, help="Comfortable with basics & ES6")
    st.slider("Java", 0, 100, 65, disabled=True, help="From school projects & OOP")
    st.slider("Python", 0, 100, 60, disabled=True, help="Still learning!")
    st.slider("PHP", 0, 100, 55, disabled=True, help="Used in HOUNDS project")
    st.slider("HTML/CSS", 0, 100, 75, disabled=True, help="Pretty comfortable here")

    st.markdown("#### 🗄️ Databases")
    st.slider("MySQL", 0, 100, 65, disabled=True, help="Used in multiple projects")
    st.slider("MongoDB", 0, 100, 60, disabled=True, help="Learning NoSQL")

with skill_col2:
    st.markdown("#### 🛠️ Frameworks & Libraries")
    st.slider("React", 0, 100, 65, disabled=True, help="Used in Wildcats project")
    st.slider("Node.js", 0, 100, 60, disabled=True, help="Backend development")
    st.slider("Express", 0, 100, 55, disabled=True, help="API development")
    st.slider("Bootstrap", 0, 100, 70, disabled=True, help="For responsive design")

    st.markdown("#### 🧰 Tools")
    st.slider("Git/GitHub", 0, 100, 60, disabled=True, help="Version control basics")
    st.slider("VS Code", 0, 100, 80, disabled=True, help="My main editor")
    st.slider("Figma", 0, 100, 50, disabled=True, help="For UI mockups")

st.markdown("---")

st.subheader("🎯 Skill Categories")

categories = ['Frontend', 'Backend', 'Database', 'Tools', 'Soft Skills']
values = [70, 60, 62, 65, 59]

fig = go.Figure(data=go.Scatterpolar(
    r=values,
    theta=categories,
    fill='toself',
    line_color='#AAFF01',
    fillcolor='rgba(170, 255, 1, 0.3)'
))

fig.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 100]
        )),
    showlegend=False,
    title="My Skill Distribution"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Learning journey
st.subheader("📚 Currently Learning")

learning_col1, learning_col2 = st.columns(2)

with learning_col1:
    st.markdown("#### 📖 In Progress")
    green_progress(0.60, "Modern JavaScript (ES6+) - 60%")
    st.markdown(" ")
    green_progress(0.45, "React Advanced Patterns - 45%")
    st.markdown("  ")
    green_progress(0.30, "Backend Development - 30%")
    st.markdown(" ")

with learning_col2:
    st.markdown("#### 🎯 Next Up")
    st.markdown('<div class="next-up-box">TypeScript basics</div>', unsafe_allow_html=True)
    st.markdown('<div class="next-up-box">API design patterns</div>', unsafe_allow_html=True)
    st.markdown('<div class="next-up-box">Testing (Jest, React Testing Library)</div>', unsafe_allow_html=True)

st.markdown("---")

st.subheader("💪 Strengths & Growth Areas")

strength_col1, strength_col2 = st.columns(2)

with strength_col1:
    st.markdown("#### ✨ What I'm Good At")
    st.markdown('<div class="strength-box">Learning new things quickly</div>', unsafe_allow_html=True)
    st.markdown('<div class="strength-box">Frontend design and layout</div>', unsafe_allow_html=True)
    st.markdown('<div class="strength-box">Problem-solving (eventually!)</div>', unsafe_allow_html=True)
    st.markdown('<div class="strength-box">Working in teams</div>', unsafe_allow_html=True)
    st.markdown('<div class="strength-box">Staying determined</div>', unsafe_allow_html=True)

with strength_col2:
    st.markdown("#### 🌱 What I'm Working On")
    st.markdown('<div class="growth-box">Backend architecture</div>', unsafe_allow_html=True)
    st.markdown('<div class="growth-box">Writing cleaner code</div>', unsafe_allow_html=True)
    st.markdown('<div class="growth-box">Time management with projects</div>', unsafe_allow_html=True)
    st.markdown('<div class="growth-box">Understanding complex algorithms</div>', unsafe_allow_html=True)
    st.markdown('<div class="growth-box">Building things outside of school</div>', unsafe_allow_html=True)