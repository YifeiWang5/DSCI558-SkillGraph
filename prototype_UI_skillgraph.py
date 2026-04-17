import streamlit as st
import streamlit.components.v1 as components
from neo4j import GraphDatabase

@st.cache_resource
def get_driver():
    return GraphDatabase.driver(
        "neo4j://127.0.0.1:7687",
        auth=("neo4j", "12345678")
    )

driver = get_driver()

if st.button("Test connection"):
    with driver.session() as session:
        result = session.run("RETURN 'connected' AS status")
        st.write([r.data() for r in result])

# -----------------------------
# Mock role / skill graph data
# -----------------------------
ROLES = [
    {
        "id": "CR01",
        "title": "Software Engineer",
        "aliases": ["software engineer", "software developer", "programmer", "application engineer"],
        "esco_occupation": "ESCO: Software Engineer",
        "description": "General software engineering role focused on building and maintaining applications, services, and systems.",
        "skills": [
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "java", "name": "Java", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
            {"id": "api", "name": "API Design", "category": "Engineering", "essential": True, "required_level": 4},
        ],
        "resources": [
            {"title": "Advanced Python Patterns", "kind": "Course", "covers": ["python"]},
            {"title": "SQL for Analytics", "kind": "Course", "covers": ["sql"]},
            {"title": "Version Control with Git", "kind": "Lab", "covers": ["git"]},
        ],
    },
    {
        "id": "CR02",
        "title": "Backend Engineer",
        "aliases": ["backend engineer", "server-side engineer", "backend developer"],
        "esco_occupation": "ESCO: Backend Engineer",
        "description": "Server-side engineer focused on APIs, services, databases, and business logic.",
        "skills": [
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "api", "name": "API Design", "category": "Engineering", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
            {"id": "docker", "name": "Docker", "category": "DevOps", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Advanced Python Patterns", "kind": "Course", "covers": ["python"]},
            {"title": "SQL for Analytics", "kind": "Course", "covers": ["sql"]},
            {"title": "Docker Containers Deep Dive", "kind": "Course", "covers": ["docker"]},
        ],
    },
    {
        "id": "CR03",
        "title": "Frontend Engineer",
        "aliases": ["frontend engineer", "frontend developer", "UI engineer", "client-side engineer"],
        "esco_occupation": "ESCO: Frontend Engineer",
        "description": "Engineer focused on client-side applications, user interfaces, and browser experiences.",
        "skills": [
            {"id": "js", "name": "JavaScript", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "react", "name": "React", "category": "Frontend", "essential": True, "required_level": 4},
            {"id": "css", "name": "CSS/HTML", "category": "Frontend", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
            {"id": "api", "name": "API Design", "category": "Engineering", "essential": False, "required_level": 3},
        ],
        "resources": [
            {"title": "Modern JavaScript Essentials", "kind": "Course", "covers": ["js", "react"]},
            {"title": "Version Control with Git", "kind": "Lab", "covers": ["git"]},
        ],
    },
    {
        "id": "CR04",
        "title": "Full-Stack Engineer",
        "aliases": ["full-stack engineer", "full stack developer", "full-stack developer"],
        "esco_occupation": "ESCO: Full-Stack Engineer",
        "description": "Engineer who works across frontend and backend layers of an application stack.",
        "skills": [
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "js", "name": "JavaScript", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "react", "name": "React", "category": "Frontend", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Modern JavaScript Essentials", "kind": "Course", "covers": ["js"]},
            {"title": "Advanced Python Patterns", "kind": "Course", "covers": ["python"]},
            {"title": "SQL for Analytics", "kind": "Course", "covers": ["sql"]},
        ],
    },
    {
        "id": "CR05",
        "title": "Platform Engineer",
        "aliases": ["platform engineer", "platform developer", "developer platform engineer"],
        "esco_occupation": "ESCO: Platform Engineer",
        "description": "Engineer who builds internal developer platforms, tooling, deployment systems, and shared infrastructure.",
        "skills": [
            {"id": "docker", "name": "Docker", "category": "DevOps", "essential": True, "required_level": 4},
            {"id": "k8s", "name": "Kubernetes", "category": "DevOps", "essential": True, "required_level": 4},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 3},
            {"id": "linux", "name": "Linux", "category": "Infrastructure", "essential": True, "required_level": 4},
        ],
        "resources": [
            {"title": "Docker Containers Deep Dive", "kind": "Course", "covers": ["docker", "k8s"]},
            {"title": "Cloud Architecture Certification", "kind": "Course", "covers": ["cloud"]},
        ],
    },
    {
        "id": "CR06",
        "title": "DevOps Engineer",
        "aliases": ["devops engineer", "release engineer", "build engineer", "infrastructure engineer"],
        "esco_occupation": "ESCO: DevOps Engineer",
        "description": "Engineer focused on build, release, deployment, automation, and infrastructure operations.",
        "skills": [
            {"id": "ci_cd", "name": "CI/CD Pipelines", "category": "DevOps", "essential": True, "required_level": 4},
            {"id": "docker", "name": "Docker", "category": "DevOps", "essential": True, "required_level": 4},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 4},
            {"id": "linux", "name": "Linux", "category": "Infrastructure", "essential": True, "required_level": 4},
        ],
        "resources": [
            {"title": "Docker Containers Deep Dive", "kind": "Course", "covers": ["docker"]},
            {"title": "Version Control with Git", "kind": "Lab", "covers": ["git"]},
        ],
    },
    {
        "id": "CR07",
        "title": "Site Reliability Engineer",
        "aliases": ["site reliability engineer", "SRE", "reliability engineer"],
        "esco_occupation": "ESCO: Site Reliability Engineer",
        "description": "Engineer responsible for reliability, observability, incident response, and service performance.",
        "skills": [
            {"id": "sre", "name": "Reliability Engineering", "category": "DevOps", "essential": True, "required_level": 4},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 4},
            {"id": "linux", "name": "Linux", "category": "Infrastructure", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 3},
            {"id": "monitor", "name": "Monitoring", "category": "DevOps", "essential": True, "required_level": 4},
        ],
        "resources": [
            {"title": "SRE Foundations", "kind": "Course", "covers": ["sre", "monitor"]},
            {"title": "Cloud Architecture Certification", "kind": "Course", "covers": ["cloud"]},
        ],
    },
    {
        "id": "CR08",
        "title": "Cloud Engineer",
        "aliases": ["cloud engineer", "cloud infrastructure engineer", "cloud platform engineer"],
        "esco_occupation": "ESCO: Cloud Engineer",
        "description": "Engineer focused on cloud infrastructure, deployment, networking, and platform services.",
        "skills": [
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 4},
            {"id": "linux", "name": "Linux", "category": "Infrastructure", "essential": True, "required_level": 4},
            {"id": "docker", "name": "Docker", "category": "DevOps", "essential": True, "required_level": 3},
            {"id": "network", "name": "Networking", "category": "Infrastructure", "essential": True, "required_level": 3},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Cloud Architecture Certification", "kind": "Course", "covers": ["cloud"]},
            {"title": "Networking Essentials", "kind": "Course", "covers": ["network"]},
        ],
    },
    {
        "id": "CR09",
        "title": "Security Engineer",
        "aliases": ["security engineer", "cybersecurity engineer", "security analyst", "application security engineer"],
        "esco_occupation": "ESCO: Security Engineer",
        "description": "Engineer focused on application, platform, and infrastructure security controls.",
        "skills": [
            {"id": "security", "name": "Security", "category": "Security", "essential": True, "required_level": 4},
            {"id": "linux", "name": "Linux", "category": "Infrastructure", "essential": True, "required_level": 3},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 3},
            {"id": "api", "name": "API Design", "category": "Engineering", "essential": False, "required_level": 3},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Cybersecurity Foundations", "kind": "Course", "covers": ["security"]},
            {"title": "Secure Coding Lab", "kind": "Lab", "covers": ["security", "api"]},
        ],
    },
    {
        "id": "CR10",
        "title": "QA Automation Engineer",
        "aliases": ["qa automation engineer", "test automation engineer", "SDET", "software test engineer"],
        "esco_occupation": "ESCO: QA Automation Engineer",
        "description": "Engineer who designs automated tests, test frameworks, and release validation pipelines.",
        "skills": [
            {"id": "qa", "name": "Test Automation", "category": "Quality", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
            {"id": "ci_cd", "name": "CI/CD", "category": "DevOps", "essential": False, "required_level": 3},
            {"id": "docker", "name": "Docker", "category": "DevOps", "essential": False, "required_level": 2},
        ],
        "resources": [
            {"title": "Automation Frameworks Lab", "kind": "Lab", "covers": ["qa", "python"]},
            {"title": "Version Control with Git", "kind": "Lab", "covers": ["git"]},
        ],
    },
    {
        "id": "CR11",
        "title": "Machine Learning Engineer",
        "aliases": ["machine learning engineer", "ML engineer", "applied machine learning engineer"],
        "esco_occupation": "ESCO: Machine Learning Engineer",
        "description": "Engineer who builds, deploys, and operationalizes machine learning models and pipelines.",
        "skills": [
            {"id": "ml", "name": "Machine Learning", "category": "AI/ML", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "stats", "name": "Statistics", "category": "Mathematics", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Machine Learning Fundamentals", "kind": "Course", "covers": ["ml", "stats"]},
            {"title": "Advanced Python Patterns", "kind": "Course", "covers": ["python"]},
        ],
    },
    {
        "id": "CR12",
        "title": "AI Engineer",
        "aliases": ["ai engineer", "artificial intelligence engineer", "genAI engineer", "LLM engineer"],
        "esco_occupation": "ESCO: AI Engineer",
        "description": "Engineer who builds AI systems using model integration, prompting, evaluation, and application logic.",
        "skills": [
            {"id": "prompt_eng", "name": "Prompt Engineering", "category": "AI/ML", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "ml", "name": "Machine Learning", "category": "AI/ML", "essential": True, "required_level": 3},
            {"id": "api", "name": "API Design", "category": "Engineering", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Generative AI Development", "kind": "Course", "covers": ["prompt_eng", "api"]},
            {"title": "Advanced Python Patterns", "kind": "Course", "covers": ["python"]},
        ],
    },
    {
        "id": "CR13",
        "title": "MLOps Engineer",
        "aliases": ["mlops engineer", "ML platform engineer", "model operations engineer"],
        "esco_occupation": "ESCO: MLOps Engineer",
        "description": "Engineer who connects ML models to deployment, monitoring, and production operations.",
        "skills": [
            {"id": "mlops", "name": "MLOps", "category": "AI/ML", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "docker", "name": "Docker", "category": "DevOps", "essential": True, "required_level": 4},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 4},
            {"id": "ml", "name": "Machine Learning", "category": "AI/ML", "essential": False, "required_level": 3},
        ],
        "resources": [
            {"title": "MLOps Engineering Guide", "kind": "Course", "covers": ["mlops", "docker"]},
            {"title": "Cloud Architecture Certification", "kind": "Course", "covers": ["cloud"]},
        ],
    },
    {
        "id": "CR14",
        "title": "Data Engineer",
        "aliases": ["data engineer", "data platform engineer", "ETL engineer", "analytics engineer"],
        "esco_occupation": "ESCO: Data Engineer",
        "description": "Engineer who builds data pipelines, warehouses, ingestion systems, and analytics infrastructure.",
        "skills": [
            {"id": "data_eng", "name": "Data Engineering", "category": "Data", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "cloud", "name": "Cloud Platforms", "category": "Cloud", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Big Data Pipelines", "kind": "Course", "covers": ["data_eng", "sql"]},
            {"title": "Cloud Architecture Certification", "kind": "Course", "covers": ["cloud"]},
        ],
    },
    {
        "id": "CR15",
        "title": "Data Scientist",
        "aliases": ["data scientist", "machine learning scientist", "applied data scientist"],
        "esco_occupation": "ESCO: Data Scientist",
        "description": "Analyst/Scientist role focused on experimentation, modeling, statistical analysis, and insights.",
        "skills": [
            {"id": "stats", "name": "Statistics", "category": "Mathematics", "essential": True, "required_level": 4},
            {"id": "python", "name": "Python", "category": "Programming", "essential": True, "required_level": 4},
            {"id": "sql", "name": "SQL", "category": "Data Analysis", "essential": True, "required_level": 4},
            {"id": "ml", "name": "Machine Learning", "category": "AI/ML", "essential": True, "required_level": 4},
            {"id": "git", "name": "Git", "category": "Tooling", "essential": True, "required_level": 3},
        ],
        "resources": [
            {"title": "Machine Learning Fundamentals", "kind": "Course", "covers": ["ml", "stats"]},
            {"title": "SQL for Analytics", "kind": "Course", "covers": ["sql"]},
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

