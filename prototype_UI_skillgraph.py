import streamlit as st
import streamlit.components.v1 as components

# -----------------------------
# Mock role / skill graph data
# -----------------------------
ROLES = [
    {
        "id": "data_scientist",
        "title": "Data Scientist",
        "aliases": ["data scientist", "ds", "scientist", "data sci"],
        "esco_occupation": "ESCO: Data Scientist",
        "description": "Analyze data, build models, and communicate insights.",
        "skills": [
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "stats", "name": "Statistics", "category": "Mathematics", "essential": True, "required_level": 4},
            {"id": "ml", "name": "Machine Learning", "category": "Machine Learning", "essential": True, "required_level": 4},
            {"id": "viz", "name": "Data Visualization", "category": "Communication", "essential": False, "required_level": 3},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": False, "required_level": 3},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": False, "required_level": 2},
            {"id": "feature", "name": "Feature Engineering", "category": "Machine Learning", "essential": True, "required_level": 4},
        ],
        "resources": [
            {"title": "Machine Learning Specialization", "kind": "Course", "covers": ["ml", "feature"]},
            {"title": "SQL for Data Science", "kind": "Course", "covers": ["sql"]},
            {"title": "Hands-On Python Practice", "kind": "Lab", "covers": ["python", "git"]},
        ],
    },
    {
        "id": "ml_engineer",
        "title": "Machine Learning Engineer",
        "aliases": ["ml engineer", "machine learning engineer", "mle", "engineer"],
        "esco_occupation": "ESCO: Machine Learning Engineer",
        "description": "Deploy and maintain ML systems in production.",
        "skills": [
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "ml", "name": "Machine Learning", "category": "Machine Learning", "essential": True, "required_level": 4},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 4},
            {"id": "docker", "name": "Docker", "category": "DevOps", "essential": True, "required_level": 3},
            {"id": "api", "name": "API Design", "category": "Engineering", "essential": False, "required_level": 3},
            {"id": "mlops", "name": "MLOps", "category": "DevOps", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": False, "required_level": 3},
            {"id": "monitor", "name": "Model Monitoring", "category": "DevOps", "essential": True, "required_level": 4},
        ],
        "resources": [
            {"title": "MLOps Engineering Guide", "kind": "Course", "covers": ["mlops", "monitor"]},
            {"title": "Docker Fundamentals", "kind": "Course", "covers": ["docker"]},
            {"title": "Cloud Deployment Lab", "kind": "Lab", "covers": ["cloud", "api"]},
        ],
    },
    {
        "id": "data_analyst",
        "title": "Data Analyst",
        "aliases": ["data analyst", "analyst", "da"],
        "esco_occupation": "ESCO: Data Analyst",
        "description": "Query data, build reports, and support decisions.",
        "skills": [
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "excel", "name": "Excel", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "viz", "name": "Data Visualization", "category": "Communication", "essential": True, "required_level": 4},
            {"id": "stats", "name": "Statistics", "category": "Mathematics", "essential": False, "required_level": 3},
            {"id": "python", "name": "Python", "category": "Programming", "essential": False, "required_level": 3},
            {"id": "story", "name": "Storytelling", "category": "Communication", "essential": False, "required_level": 3},
            {"id": "dash", "name": "Dashboards", "category": "BI", "essential": True, "required_level": 4},
        ],
        "resources": [
            {"title": "SQL Mastery Path", "kind": "Course", "covers": ["sql"]},
            {"title": "Tableau / BI Dashboard Lab", "kind": "Lab", "covers": ["dash", "viz"]},
            {"title": "Statistics Refresher", "kind": "Guide", "covers": ["stats"]},
        ],
    },
]

PROFICIENCY_LABELS = {
    1: "Basic",
    2: "Working",
    3: "Competent",
    4: "Strong",
    5: "Expert",
}


# -----------------------------
# Helpers
# -----------------------------
def scroll_to_top():
    # JavaScript to scroll to the top
    js = '''
    <script>
        var body = window.parent.document.querySelector(".main");
        body.scrollTop = 0;
    </script>
    '''
    components.html(js, height=0)


def normalize(value: str) -> str:
    return "".join(ch.lower() for ch in value if ch.isalnum() or ch.isspace()).strip()


def role_matches_query(role: dict, query: str) -> bool:
    if not query:
        return True
    q = normalize(query)
    haystack = [normalize(role["title"])] + [normalize(alias) for alias in role["aliases"]]
    return any(text.startswith(q) or q in text for text in haystack)


def get_role_options(query: str):
    matches = [role for role in ROLES if role_matches_query(role, query)]
    return matches if matches else ROLES


def score_skill(candidate_level: int, required_level: int, essential: bool, selected: bool) -> float:
    if not selected:
        return 0.0
    base = min(candidate_level / required_level, 1.0)
    weight = 1.25 if essential else 0.75
    return min(base * weight, 1.25)


def calculate_analysis(role: dict, skill_state: dict):
    evaluated = []
    for skill in role["skills"]:
        state = skill_state.get(skill["id"], {"selected": False, "level": 3})
        selected = bool(state["selected"])
        level = int(state["level"]) if selected else 0
        partial_score = score_skill(level, skill["required_level"], skill["essential"], selected)
        evaluated.append(
            {
                **skill,
                "selected": selected,
                "candidate_level": level,
                "partial_score": partial_score,
                "gap": max(skill["required_level"] - level, 0) if selected else skill["required_level"],
            }
        )

    total_weight = sum(1.25 if s["essential"] else 0.75 for s in evaluated)
    earned = sum(s["partial_score"] for s in evaluated)
    overall = round((earned / total_weight) * 100) if total_weight else 0

    matched = [s for s in evaluated if s["selected"]]
    missing = [s for s in evaluated if not s["selected"]]

    category_scores = {}
    for s in evaluated:
        bucket = category_scores.setdefault(s["category"], {"points": 0.0, "total": 0.0})
        bucket["points"] += s["partial_score"]
        bucket["total"] += 1.25 if s["essential"] else 0.75

    categories = [
        {"category": category, "pct": round((vals["points"] / vals["total"]) * 100) if vals["total"] else 0}
        for category, vals in category_scores.items()
    ]
    categories.sort(key=lambda x: x["pct"], reverse=True)

    resources = []
    for resource in role["resources"]:
        missing_hits = sum(1 for skill_id in resource["covers"] if any(m["id"] == skill_id for m in missing))
        resources.append({**resource, "fit": missing_hits})
    resources.sort(key=lambda x: x["fit"], reverse=True)

    return {
        "overall": overall,
        "matched": matched,
        "missing": missing,
        "categories": categories,
        "resources": resources,
        "evaluated": evaluated,
    }


def score_color(score: int) -> str:
    if score >= 80:
        return "#10b981"
    if score >= 60:
        return "#f59e0b"
    return "#ef4444"


# -----------------------------
# App
# -----------------------------
st.set_page_config(page_title="Career Skill Matching Demo", layout="centered")

st.title("Career Skill Matching Demo")
st.caption("Three steps: choose a role → enter your skills → view your match dashboard")

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 1
if "role_query" not in st.session_state:
    st.session_state.role_query = ""
if "selected_role_id" not in st.session_state:
    st.session_state.selected_role_id = None
if "skill_state" not in st.session_state:
    st.session_state.skill_state = {}

with st.sidebar:
    st.header("Demo controls")
    st.write(f"Current step: **{st.session_state.step} / 3**")
    if st.button("Reset & start over"):
        for key in ["step", "role_query", "selected_role_id", "skill_state"]:
            if key in st.session_state:
                del st.session_state[key]
        # Trigger the scroll to top
        scroll_to_top()
        st.rerun()

# Step progress indicator
step_labels = ["1 · Role", "2 · Skills", "3 · Dashboard"]
cols_indicator = st.columns(3)
for i, label in enumerate(step_labels):
    with cols_indicator[i]:
        if st.session_state.step == i + 1:
            st.markdown(f"**:blue[{label}]**")
        elif st.session_state.step > i + 1:
            st.markdown(f"~~{label}~~ ✓")
        else:
            st.markdown(f"_{label}_")

st.divider()

# ---------------------------
# Step 1: Role Selection
# ---------------------------
if st.session_state.step == 1:
    st.subheader("Step 1 · Choose your target role")
    st.write("Type initials or a partial title, then choose a target role.")

    st.session_state.role_query = st.text_input(
        "Job title / initials",
        value=st.session_state.role_query,
        placeholder="e.g. ds, ml eng, data an...",
    )

    suggestions = get_role_options(st.session_state.role_query)
    option_labels = [f"{r['title']} — {r['esco_occupation']}" for r in suggestions]
    selected_label = st.selectbox(
        "Suggested roles",
        option_labels,
        index=0,
        help="This simulates a backend lookup that returns occupation-linked skills.",
    )
    chosen_role = suggestions[option_labels.index(selected_label)]
    st.session_state.selected_role_id = chosen_role["id"]

    st.info(chosen_role["description"])

    st.write("")
    if st.button("Next: Enter your skills →", type="primary"):
        # Trigger the scroll to top
        scroll_to_top()
        st.session_state.step = 2
        st.rerun()

# ---------------------------
# Step 2: Candidate Skills
# ---------------------------
elif st.session_state.step == 2:
    selected_role = next((r for r in ROLES if r["id"] == st.session_state.selected_role_id), None)

    st.subheader(f"Step 2 · Your skills for: {selected_role['title'] if selected_role else '—'}")

    if not selected_role:
        st.warning("No role selected. Please go back to Step 1.")
    else:
        st.write("Check each skill you have, then set your proficiency level.")

        grouped = {}
        for skill in selected_role["skills"]:
            grouped.setdefault(skill["category"], []).append(skill)

        for category, skills in grouped.items():
            with st.expander(category, expanded=True):
                for skill in skills:
                    current = st.session_state.skill_state.get(skill["id"], {"selected": False, "level": 3})
                    selected = st.checkbox(
                        f"{skill['name']} {'(essential)' if skill['essential'] else '(optional)'}",
                        value=current["selected"],
                        key=f"select_{skill['id']}",
                    )
                    level = st.slider(
                        f"Proficiency for {skill['name']}",
                        min_value=1,
                        max_value=5,
                        value=int(current["level"]),
                        key=f"level_{skill['id']}",
                    )
                    st.session_state.skill_state[skill["id"]] = {"selected": selected, "level": level}
                    st.caption(f"Required level: {skill['required_level']}/5 · Current: {PROFICIENCY_LABELS[level]}")
                    st.divider()

    col_back, col_next = st.columns([1, 1])
    with col_back:
        if st.button("← Back to role selection"):
            # Trigger the scroll to top
            scroll_to_top()
            st.session_state.step = 1
            st.rerun()
    with col_next:
        if st.button("Next: View dashboard →", type="primary"):
            # Trigger the scroll to top
            scroll_to_top()
            st.session_state.step = 3
            st.rerun()

# ---------------------------
# Step 3: Match Dashboard
# ---------------------------
elif st.session_state.step == 3:
    selected_role = next((r for r in ROLES if r["id"] == st.session_state.selected_role_id), None)

    st.subheader(f"Step 3 · Match dashboard for: {selected_role['title'] if selected_role else '—'}")

    if not selected_role:
        st.warning("No role selected. Please go back to Step 1.")
    else:
        analysis = calculate_analysis(selected_role, st.session_state.skill_state)

        st.markdown(
            f"<h1 style='margin-top:0; color:{score_color(analysis['overall'])};'>{analysis['overall']}%</h1>",
            unsafe_allow_html=True,
        )
        st.write("Overall match score")
        st.caption("Weighted by proficiency, essentiality, and completeness.")

        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Matched skills", len(analysis["matched"]))
        with col_b:
            st.metric("Missing skills", len(analysis["missing"]))

        st.markdown("#### Matched skills")
        if analysis["matched"]:
            for skill in analysis["matched"]:
                st.write(f"- {skill['name']} ({skill['candidate_level']}/5)")
        else:
            st.write("No skills selected yet.")

        st.markdown("#### Missing skills / gaps")
        if analysis["missing"]:
            for skill in analysis["missing"]:
                st.write(f"- {skill['name']} (required {skill['required_level']}/5)")
        else:
            st.write("No gaps.")

        st.markdown("#### Category signals")
        for row in analysis["categories"][:4]:
            st.write(f"{row['category']}: {row['pct']}%")
            st.progress(row["pct"] / 100)

        st.markdown("#### Recommended learning resources")
        for resource in analysis["resources"]:
            covered = []
            for skill_id in resource["covers"]:
                skill = next((s for s in selected_role["skills"] if s["id"] == skill_id), None)
                if skill:
                    covered.append(skill["name"])
            covered_text = ", ".join(covered) if covered else "Related gaps"
            st.write(f"- **{resource['title']}** ({resource['kind']}) — best for: {covered_text}")

        st.markdown("#### Scoring model")
        st.write(
            "A selected skill gets partial or full credit based on how close the candidate proficiency is to the required level. "
            "Essential skills are weighted more heavily than optional skills."
        )

    

    if st.button("← Back to skill entry"):
        st.session_state.step = 2
        st.rerun()
    # Scroll to top after all content is rendered
    scroll_to_top()

st.divider()

