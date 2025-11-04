import streamlit as st
import os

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

st.title("💼 My Projects")

def green_info(text):
    st.markdown(f"""
        <div style="
            background-color: #262730;
            border-left: 4px solid #AAFF01;
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
            color: whitesmoke;
        ">
            ℹ️ {text}
        </div>
    """, unsafe_allow_html=True)

green_info("These are all school projects, but they represent what I've learned so far. Working on building personal projects soon!")

st.markdown("---")

with st.expander("🛍️ HOUNDS - Full-Stack Clothing Store", expanded=True):
    proj_col1, proj_col2 = st.columns([2, 1])

    with proj_col1:
        st.markdown("### Bold Streetwear Platform")
        st.write("""
        A full-stack e-commerce platform for bold streetwear that defines modern urban style.
        This was my introduction to building a complete web application from front to back.

        **What I learned:**
        - Building a complete e-commerce flow
        - Managing databases for products and orders
        - User authentication and sessions
        - Responsive design principles
        - Working with a team on a bigger project

        **Features:**
        - Product catalog with categories
        - Shopping cart functionality
        - User registration and login
        - Order management system
        - Admin dashboard
        """)

        st.markdown("**Tech Stack:**")
        tech_badges = "`Java` `JavaFX` `MySQL`"
        st.markdown(tech_badges)

    with proj_col2:
        if os.path.exists(os.path.join(os.getcwd(),"static","hounds.png")):
            st.image(os.path.join(os.getcwd(),"static","hounds.png"))
        st.metric("Type", "School Project")
        st.metric("Team Size", "5 members")
        st.metric("Duration", "1 semester")
        green_progress(1.0,"100%")
        st.markdown("  ")

with st.expander("🛒 Wildcats Marketplace - CIT-U Student Platform"):
    proj_col1, proj_col2 = st.columns([2, 1])

    with proj_col1:
        st.markdown("### Online Marketplace for CIT-U Students")
        st.write("""
        A marketplace platform designed specifically for CIT-U students to buy and sell items 
        within the university community. This project really pushed me to think about user experience 
        and community features.

        **What I learned:**
        - Thinking about target users (students!)
        - Building community features
        - File upload and image handling
        - Search and filter functionality
        - Security considerations for user data

        **Features:**
        - Student-only registration (CIT-U email)
        - Post items for sale
        - Search and browse listings
        - Direct messaging between buyers/sellers
        - User ratings and reviews
        """)

        st.markdown("**Tech Stack:**")
        tech_badges = "`React` `Node.js` `MongoDB` `Django`"
        st.markdown(tech_badges)

    with proj_col2:
        if os.path.exists(os.path.join(os.getcwd(),"static","wildcats.png")):
            st.image(os.path.join(os.getcwd(),"static","wildcats.png"))
        st.metric("Type", "School Project")
        st.metric("Team Size", "5 members")
        st.metric("Duration", "1 semester")
        green_progress(0.75,"75%")
        st.markdown("  ")

with st.expander("🎮 Project WOU - 2D RPG Game"):
    proj_col1, proj_col2 = st.columns([2, 1])

    with proj_col1:
        st.markdown("### 2D RPG Adventure Game")
        st.write("""
        A 2D RPG game built using Java. This was probably the most challenging project because 
        game development is SO different from web development. But it taught me a lot about 
        object-oriented programming and game loops.

        **What I learned:**
        - Object-oriented programming concepts
        - Game loops and state management
        - Sprite animation and movement
        - Collision detection
        - Java Swing for graphics
        - Managing multiple game objects

        **Features:**
        - Character movement and controls
        - Multiple game levels
        - Enemy AI (basic)
        - Inventory system
        - Simple combat mechanics
        - Save/Load game functionality
        """)

        st.markdown("**Tech Stack:**")
        tech_badges = "`Java` `JavaFX` `OOP`"
        st.markdown(tech_badges)

    with proj_col2:
        if os.path.exists(os.path.join(os.getcwd(),"static","projectwou.png")):
            st.image(os.path.join(os.getcwd(),"static","projectwou.png"))
        st.metric("Type", "School Project")
        st.metric("Team Size", "5 members")
        st.metric("Duration", "1 semester")
        green_progress(1.0,"100%")
        st.markdown("  ")

st.markdown("---")

st.subheader("🌱 What's Next?")
st.write("""
I'm planning to start working on personal projects soon! Some ideas I'm thinking about:
- A personal blog/portfolio website (like this, but more polished!)
- A study planner app for students
- A recipe sharing platform
- Contributing to open source projects

Stay tuned! 💪
""")