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

    .footer-text {
        text-align: center;
        color: #5A8000;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📞 Let's Connect!")

st.write("Feel free to reach out! Whether you want to chat about projects, share advice, or just say hi. 💬")

contact_col1, contact_col2 = st.columns([2, 1])

with contact_col1:
    st.subheader("📨 Send a Message")

    with st.form("contact_form"):
        name = st.text_input("Your Name *")
        email = st.text_input("Your Email *")
        subject = st.selectbox(
            "What's this about? *",
            ["Just saying hi!", "Project collaboration", "Study group/help",
            "Career advice", "Other"]
        )
        message = st.text_area("Message *", height=200,
                placeholder="Say hi or ask anything!")

        submitted = st.form_submit_button("Send Message 🌸", use_container_width=True)

        if submitted:
            if name and email and message:
                st.success("✨ Thank you! I'll get back to you soon!")
                st.balloons()
            else:
                st.error("Oops! Please fill in all the fields.")

with contact_col2:
    st.subheader("📍 Contact Info")

    st.markdown("**📧 Email**")
    st.write("mitsuki.koga@cit.edu")

    st.markdown("**🏫 School**")
    st.write("Cebu Institute of Technology - University")

    st.markdown("**📍 Location**")
    st.write("Cebu, Philippines")

    st.markdown("**⏰ Response Time**")
    st.write("Usually within 1-2 days (when not drowning in deadlines 😅)")

    st.markdown("---")

    st.subheader("🌐 Find Me Online")
    if st.button("💻 GitHub", use_container_width=True):
        st.write("github.com/mitsukikoga")
    if st.button("💼 LinkedIn", use_container_width=True):
        st.write("linkedin.com/in/mitsukikoga")

st.markdown("---")

# FAQ
st.subheader("❓ Common Questions")

with st.expander("💼 Are you looking for internships?"):
    st.write("Yes! I'm open to internship opportunities, especially in full-stack development. Still learning, but eager to gain real-world experience!")

with st.expander("👥 Want to collaborate on projects?"):
    st.write("Absolutely! I'm always down to working with other students on projects. It's a great way to learn together!")

with st.expander("📚 Can you help me with [subject]?"):
    st.write("I can try! I'm still learning too, but if it's something I know, I'm happy to help. We can figure it out together!")

with st.expander("💭 Do you do freelance work?"):
    st.write("Not yet! I'm still building my skills and portfolio. But maybe in the future once I'm more confident!")

st.markdown('<p class="footer-text">© 2025 Amiel Joshua Penaflor | CS365</p>', unsafe_allow_html=True)