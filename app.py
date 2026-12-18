
import requests
import streamlit as st

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Skill-to-Project Matching Platform",
    page_icon="🎓",
    layout="wide"
)

# CUSTOM STYLING
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    color: #173b70;
    font-size: 32px;
    font-weight: bold;
}
.subtitle {
    color: #555;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("🎓 SkillMatch")
st.sidebar.write("Find projects. Build skills.")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Find Projects", "About"]
)

# HOME PAGE
if page == "Home":

    st.markdown(
        '<p class="title">Welcome to SkillMatch 🚀</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Discover mini-projects that match '
        'your skills and interests.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Project Categories", "7")
    col2.metric("Recommendation System", "Smart Matching")
    col3.metric("Target Users", "Students")

    st.info(
        "Our platform helps students select suitable mini-projects "
        "and identify the skills they need to learn."
    )

# FIND PROJECTS PAGE
elif page == "Find Projects":

    st.title("🔍 Find Your Mini-Project")
    st.write("Enter your information below.")

    with st.form("student_details"):

        st.subheader("Technical Skills")

        skills = st.multiselect(
            "What skills do you know?",
            [
                "Python", "C", "Java", "HTML", "CSS",
                "JavaScript", "SQL", "Machine Learning",
                "Pandas", "Data Science"
            ]
        )

        st.subheader("Learning Interests")

        interests = st.multiselect(
            "What are you interested in?",
            [
                "Artificial Intelligence",
                "Web Development",
                "Healthcare",
                "Education",
                "Agriculture",
                "Cybersecurity",
                "Data Science"
            ]
        )

        st.subheader("Experience Level")

        level = st.selectbox(
            "Choose your level",
            ["Beginner", "Intermediate", "Advanced"]
        )

        submit = st.form_submit_button(
            "🚀 Find My Projects",
            use_container_width=True
        )

    # PROCESS STUDENT INPUT
    if submit:

        if not skills and not interests:
            st.warning(
                "Please select at least one skill or interest."
            )
            st.session_state.pop("results", None)

        else:
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/students",
                    json={
                        "name": "Student",
                        "skills": skills,
                        "interests": interests,
                        "difficulty": level
                    },
                    timeout=30
                )

                response.raise_for_status()

                data = response.json()

                results = data["recommendations"]

                st.session_state["results"] = results

                st.success(
                    "Recommendations generated successfully!"
                )

            except requests.exceptions.RequestException as e:
                st.error(
                    f"Could not connect to backend: {e}"
                )
                st.session_state.pop("results", None)

            except (KeyError, ValueError) as e:
                st.error(
                    f"Invalid response received from backend: {e}"
                )
                st.session_state.pop("results", None)

    # DISPLAY RECOMMENDATIONS
    if st.session_state.get("results") is not None:

        st.divider()
        st.subheader("🎯 Recommended Mini Projects")

        results = st.session_state["results"]

        if not results:
            st.warning(
                "No matching projects found. Try selecting "
                "different skills or interests."
            )

        else:

            # FILTERS
            col1, col2 = st.columns(2)

            with col1:
                selected_domain = st.selectbox(
                    "Filter by Domain",
                    ["All"] + sorted({
                        p["domain"] for p in results
                    })
                )

            with col2:
                selected_difficulty = st.selectbox(
                    "Filter by Difficulty",
                    [
                        "All", "Beginner",
                        "Intermediate", "Advanced"
                    ]
                )

            # APPLY FILTERS
            filtered_projects = results.copy()

            if selected_domain != "All":
                filtered_projects = [
                    p for p in filtered_projects
                    if p["domain"] == selected_domain
                ]

            if selected_difficulty != "All":
                filtered_projects = [
                    p for p in filtered_projects
                    if p["difficulty"].lower()
                    == selected_difficulty.lower()
                ]

            # SORT BY MATCH SCORE
            filtered_projects = sorted(
                filtered_projects,
                key=lambda p: p["match_score"],
                reverse=True
            )

            # TOP 5 PROJECTS
            filtered_projects = filtered_projects[:5]

            st.info(
                f"Showing {len(filtered_projects)} "
                "best matching projects."
            )

            if not filtered_projects:
                st.warning(
                    "No projects match these filters. "
                    "Please select All or try another filter."
                )

            else:

                # SKILL GAP ANALYSIS
                st.divider()
                st.subheader("📚 Your Skill Gap Analysis")

                all_missing_skills = set()

                for project in filtered_projects:
                    all_missing_skills.update(
                        project["missing_skills"]
                    )

                if all_missing_skills:

                    st.write(
                        "These are the skills you can learn to "
                        "improve your ability to build the "
                        "recommended projects:"
                    )

                    for skill in sorted(all_missing_skills):
                        st.write(f"📌 {skill}")

                else:
                    st.success(
                        "Great! You already have all the required "
                        "skills for these recommended projects."
                    )

                # PROJECT CARDS
                for project in filtered_projects:

                    with st.container(border=True):

                        st.markdown(
                            f"### {project['title']}"
                        )

                        st.write(project["description"])

                        col1, col2 = st.columns(2)

                        with col1:
                            st.write(
                                "**Domain:**",
                                project["domain"]
                            )
                            st.write(
                                "**Difficulty:**",
                                project["difficulty"]
                            )

                        with col2:
                            score = project["match_score"]

                            st.write(
                                "**Match Score:**",
                                f"{score}%"
                            )

                            st.progress(
                                max(0, min(100, int(score)))
                            )

                        st.write(
                            "**Skills you already know:**",
                            ", ".join(
                                project["matched_skills"]
                            ) or "None"
                        )

                        st.write(
                            "**Skills you can learn:**",
                            ", ".join(
                                project["missing_skills"]
                            ) or "None"
                        )

# ABOUT PAGE
elif page == "About":

    st.title("ℹ️ About SkillMatch")

    st.write("""
    SkillMatch is an educational project recommendation platform.

    Its purpose is to:

    - Recommend mini-projects based on student skills.
    - Match project ideas with learning interests.
    - Identify missing technical skills.
    - Help students improve their practical knowledge.

    Developed for HACKNOVA 2K26.
    """)