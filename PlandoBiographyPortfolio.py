import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Plando | Portfolio",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown(
    """
    <style>
    /* 1. Sidebar Width */
    section[data-testid="stSidebar"] {
        width: 350px !important; 
    }

    /* Custom styling for progress bars (optional, for better visibility) */
    .stProgress > div > div > div > div {
        background-color: #5A67D8; /* Custom progress color */
    }
    </style>
    """,
    unsafe_allow_html=True,
)

PERSONA_NAME = "Kyle N. Plando"
PERSONA_TITLE = "Software Engineer & Junior Game Developer"

PROFILE_IMAGE_URL = "https://i.imgur.com/YExdAMX.png"

CONTACT_EMAIL = "kyleplando234@gmail.com"
CONTACT_LINKEDIN = "https://www.linkedin.com/in/kyle-plando-065075399/"
CONTACT_GITHUB = "https://github.com/Keloyys"

st.sidebar.markdown(
    f"""
    <div style="
        display: flex;
        justify-content: center;
        margin-bottom: 15px;
    ">
        <img src="{PROFILE_IMAGE_URL}" 
             style="
                width: 250px;
                height: 250px;
                border-radius: 50%;
                object-fit: cover;
                border: 3px solid #5A67D8; /* Added a subtle border color */
             "
        >
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown(
    f"""
    <div style="text-align: center; margin-bottom: 20px;">
        <h2 style="margin: 5px 0;">{PERSONA_NAME}</h2>
        <p style="margin: 0; font-weight: 500;">{PERSONA_TITLE}</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.subheader("Contact & Connect")
st.sidebar.link_button("📧 Email Me", f"mailto:{CONTACT_EMAIL}")
st.sidebar.link_button("🔗 LinkedIn Profile", CONTACT_LINKEDIN)
st.sidebar.link_button("🐙 GitHub Repos", CONTACT_GITHUB)

tab1, tab2, tab3 = st.tabs(["👤 About Me (Autobiography)", "🚀 Project Portfolio", "🛠️ Skills"])

with tab1:
    st.header("About me")
    st.write(
        f"""Hello! I'm {PERSONA_NAME}, I am a 3rd-year Computer Science student with a strong passion for software development, problem-solving, and building efficient, scalable solutions.

I have hands-on experience in multiple programming languages including Python, C++, C, Kotlin, and Java, allowing me to work across different paradigms such as procedural, object-oriented, and mobile application development. Throughout my academic journey, I’ve developed projects ranging from low-level system programs to Android applications and backend services.

I enjoy learning new technologies, improving my coding practices, and taking on challenges that help me grow as a developer. I am highly motivated, adaptable, and eager to apply my skills to real-world projects and collaborative environments."""
    )

    st.subheader("My Analytical Impact")
    col1, col2, col3 = st.columns(3)

    col1.metric("Years Experience", "3+", "+1 year")
    col2.metric("Projects Delivered", "14", "99% Success Rate")
    col3.metric("Strong Programming Language", "Java", "Increased engagement by 25%")

    st.markdown("---")

    st.subheader("Educational Background")
    st.markdown("""
    - **B.S. in Computer Science (BSCS)**, Cebu Institute of Technology - University (3rd Year)
    - **Secondary Education**, Cebu Institute of Technology - University
    - **Primary Education**, Cebu Institute of Technology - University
    """)
    st.write("My long-term academic journey at CIT-U has provided a continuous foundation in technical principles.")

with tab2:
    st.header("Programming Projects")
    st.write("A selection of my best work demonstrating skills in various programming language.")

    project_data = {
        'Project Name': ["School Community Platform(CampusHive)", "2D Roguelike Action Game(Unworthy)",
                         "Inventory Management System(StoreStock)", "Emergency Application(Alert)",
                         "Digital Image Processor", "Job Finder(BlueHire)"],
        'Language': ["Kotlin", "Java", "Python", "Python", "Python", "Pyton"],
        'Year': [2024, 2022, 2024, 2025, 2025, 2025]
    }
    df = pd.DataFrame(project_data)

    st.subheader("Project Summary Table")
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("---")

    st.subheader("Visuals & Badges")

    proj_col1, proj_col2 = st.columns([1, 2])

    with proj_col1:
        st.image(
            "https://i.imgur.com/SiQxC0v.jpeg",
            caption="Unworthy Group Picture",
            use_container_width=True
        )
        st.info("Status: Fully Operational")

    with proj_col2:
        st.markdown("""
        **Objective:** Make a game with graphical user interface.

        **Methodology:**
        1. Concept & Idea
        2. Planning & Pre-production
        3. Game Design & Prototyping
        4. Development / Production
        5. Testing & Quality Assurance
        6. Deployment / Release
        7. Post-release / Maintenance

        **Awards:** Best UI Design & Production.
        """)

with tab3:
    st.header("Technical Skills & Expertise")
    st.write(
        "A detailed breakdown of my proficiency across programming languages, frameworks, and development tools. Progress bars represent self-assessed confidence.")

    st.markdown("---")

    st.subheader("1. Core Programming Languages")

    lang_col1, lang_col2 = st.columns(2)

    with lang_col1:
        st.markdown("**Python** (Intermediate-Advanced)")
        st.progress(85)
        st.markdown("**Java / Kotlin** (Advanced OOP & Mobile)")
        st.progress(90)
        st.markdown("**C++** (Intermediate Data Structures)")
        st.progress(75)

    with lang_col2:
        st.markdown("**C** (Low-Level Systems)")
        st.progress(65)
        st.markdown("**JavaScript** (Basic Web Dev)")
        st.progress(50)
        st.markdown("**SQL** (Database Queries)")
        st.progress(70)

    st.markdown("---")

    st.subheader("2. Frameworks, Libraries, & Tools")

    tool_col1, tool_col2, tool_col3 = st.columns(3)

    with tool_col1:
        st.markdown("""
        #### Mobile / Game
        - **Android SDK / Studio**
        - **Unity** (Basic 2D)
        - **JavaFX** (Desktop UI)
        """)

    with tool_col2:
        st.markdown("""
        #### Data / Web
        - **Streamlit** (Dashboards)
        - **Pandas / NumPy**
        - **Matplotlib / Seaborn**
        """)

    with tool_col3:
        st.markdown("""
        #### Version Control / CI
        - **Git / GitHub** (Proficient)
        - **Docker** (Basic Containerization)
        - **JIRA / Agile**
        """)

    st.markdown("---")

    st.subheader("3. Core Development Concepts")
    st.markdown("""
    - **Object-Oriented Programming (OOP)**: Highly proficient, focused on clean architecture and design patterns.
    - **Data Structures & Algorithms (DSA)**: Solid foundation in essential structures (linked lists, trees, graphs) and complexity analysis.
    - **Database Management**: Experience with MySQL and basic NoSQL (Firebase/MongoDB) concepts.
    - **Debugging & Testing**: Strong skills in methodical debugging and unit testing.
    """)

st.markdown("---")
