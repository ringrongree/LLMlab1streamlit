import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Nolan Ling | Resume",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 {
    font-family: 'Space Mono', monospace;
}

.hero-name {
    font-family: 'Space Mono', monospace;
    font-size: 3.5rem;
    font-weight: 700;
    letter-spacing: -2px;
    line-height: 1;
    background: linear-gradient(135deg, #00d4ff 0%, #7b2ff7 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-title {
    font-family: 'DM Sans', sans-serif;
    font-size: 1.1rem;
    color: #aaa;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 0.2rem;
}

.contact-pill {
    display: inline-block;
    background: rgba(123,47,247,0.15);
    border: 1px solid rgba(123,47,247,0.4);
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.82rem;
    color: #c8b0ff;
    margin: 3px;
}

.section-tag {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #00d4ff;
    margin-bottom: 4px;
}

.card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
}

.card:hover {
    border-color: rgba(123,47,247,0.4);
    background: rgba(123,47,247,0.05);
}

.job-title {
    font-family: 'Space Mono', monospace;
    font-size: 1rem;
    font-weight: 700;
    color: #e8e8f0;
}

.company {
    color: #00d4ff;
    font-size: 0.9rem;
    font-weight: 500;
}

.date-badge {
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    color: #888;
    background: rgba(255,255,255,0.05);
    padding: 2px 8px;
    border-radius: 4px;
}

.skill-tag {
    display: inline-block;
    background: rgba(0,212,255,0.1);
    border: 1px solid rgba(0,212,255,0.25);
    color: #00d4ff;
    border-radius: 6px;
    padding: 3px 10px;
    font-size: 0.78rem;
    margin: 2px;
    font-family: 'Space Mono', monospace;
}

.win-badge {
    background: linear-gradient(135deg, #f7c948, #ff8c00);
    color: #1a1a2e;
    font-weight: 700;
    border-radius: 6px;
    padding: 2px 10px;
    font-size: 0.75rem;
    font-family: 'Space Mono', monospace;
}

[data-testid="stSidebar"] {
    background: rgba(10,10,20,0.95);
    border-right: 1px solid rgba(255,255,255,0.06);
}

.stSelectbox label, .stSlider label, .stCheckbox label, .stMultiSelect label {
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 1px;
    color: #aaa !important;
}

hr {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.08);
    margin: 1.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Data ──────────────────────────────────────────────────────────────────────

skills_data = {
    "Languages":       ["Python", "Java", "SQL", "R", "MATLAB", "Bash", "C++", "JavaScript"],
    "Libraries":       ["Pandas", "NumPy", "Matplotlib", "Scikit-Learn", "Regex", "Jieba", "Spring Boot"],
    "ML & AI":         ["PyTorch", "TensorFlow", "Scikit-learn", "RAG", "Vector DB", "MLflow"],
    "Cloud & Infra":   ["AWS", "Azure", "Firebase"],
}

skill_proficiency = {
    "Python": 95, "Java": 80, "SQL": 85, "R": 70, "Bash": 75,
    "C++": 65, "JavaScript": 72, "MATLAB": 60,
    "PyTorch": 85, "TensorFlow": 80, "RAG": 88, "MLflow": 72,
    "AWS": 75, "Azure": 80, "Firebase": 70,
    "Pandas": 92, "NumPy": 90, "Scikit-learn": 88, "Spring Boot": 78,
}

experience = [
    {
        "role": "Software Engineer",
        "company": "HongMall",
        "location": "Toronto, ON",
        "start": 2024.4,
        "end": 2024.9,
        "months": 5,
        "highlights": [
            "Increased product views by 21% via ML recommendation system",
            "TF-IDF & entropy NLP — shortened product text by 60%",
            "S3 ETL pipeline: +380% efficiency via multi-threading",
            "Trie-tree cross-language search auto-completion",
            "Built 10+ Spring Boot APIs across micro-services",
        ],
        "tags": ["Python", "NLP", "KNN", "PCA", "AWS S3", "Spring Boot"],
    },
    {
        "role": "Data Engineer",
        "company": "Ministry of Health",
        "location": "Toronto, ON",
        "start": 2023.4,
        "end": 2023.9,
        "months": 5,
        "highlights": [
            "Azure Data Lake file upload/download APIs & web interfaces",
            "Automated file-type scanning & data visualization scripts",
        ],
        "tags": ["Python", "Azure", "APIs"],
    },
    {
        "role": "Data Engineer",
        "company": "Ministry of Health",
        "location": "Toronto, ON",
        "start": 2022.4,
        "end": 2022.9,
        "months": 5,
        "highlights": [
            "Large-scale data migration from local files to database",
            "Automated encryption/decryption via Bash & shell scripting",
        ],
        "tags": ["Bash", "SQL", "Python"],
    },
]

projects = [
    {
        "name": "Bond — Capstone Project",
        "desc": "Multi-Modal document organizing & retrieval system. Applied chunking, embeddings, and alignment to unstructured multimedia data.",
        "tags": ["RAG", "Embeddings", "Vector DB", "Multimodal"],
        "award": None,
    },
    {
        "name": "Policy Royale — FINTECH 80",
        "desc": "Autonomous vehicle insurance underwriter PoC using RAG & LLMs, backed by IoT data and dynamic mathematical models.",
        "tags": ["RAG", "LLM", "FinTech", "IoT"],
        "award": "🥇 1st Place International",
    },
    {
        "name": "JinSha Theatre Website",
        "desc": "Led a 3-person team to develop and launch a promotional website for a musical theatre production.",
        "tags": ["Web Dev", "Leadership"],
        "award": None,
    },
    {
        "name": "Meal Review Generator",
        "desc": "Fine-tuned LLM for meal generation with beam-search and top-k sampling; reduced model loss via hyperparameter optimization.",
        "tags": ["PyTorch", "LLM Fine-tuning", "NLP"],
        "award": None,
    },
]

education = [
    {"Degree": "Masters of Management Analytics", "School": "University of Toronto", "Year": "2026 (Expected)", "Location": "Toronto, ON"},
    {"Degree": "BSc Computer Science (Honours)", "School": "Queen's University",        "Year": "2025",            "Location": "Kingston, ON"},
]

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🎛️ Explorer")
    st.markdown("---")

    section = st.selectbox(
        "JUMP TO SECTION",
        ["Overview", "Experience", "Skills", "Projects", "Education"],
    )

    st.markdown("---")

    # Widget 1 — skill category filter
    selected_categories = st.multiselect(
        "SKILL CATEGORIES",
        options=list(skills_data.keys()),
        default=list(skills_data.keys()),
    )

    # Widget 2 — experience year range slider
    year_range = st.slider(
        "EXPERIENCE YEAR RANGE",
        min_value=2022,
        max_value=2025,
        value=(2022, 2025),
        step=1,
    )

    # Widget 3 — show only award-winning projects
    awards_only = st.checkbox("🏆 Show award-winning projects only", value=False)

    # Widget 4 — chart type toggle
    chart_type = st.selectbox(
        "SKILLS CHART TYPE",
        ["Horizontal Bar", "Radar", "Treemap"],
    )

    st.markdown("---")
    st.markdown(
        "<div style='font-size:0.72rem;color:#555;font-family:Space Mono,monospace;'>Built with Streamlit · 2025</div>",
        unsafe_allow_html=True,
    )

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-name">NOLAN LING</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Software Engineer · Data Engineer · ML Enthusiast</div>', unsafe_allow_html=True)
st.markdown("""
<div style="margin-top:0.8rem;">
  <span class="contact-pill">📧 nolan.ling.2003@gmail.com</span>
  <span class="contact-pill">🔗 linkedin.com/in/nolan-ling</span>
  <span class="contact-pill">📞 647-355-0015</span>
  <span class="contact-pill">📍 Toronto, ON</span>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ── OVERVIEW ──────────────────────────────────────────────────────────────────
if section == "Overview":
    col1, col2, col3, col4 = st.columns(4)
    for col, (label, val) in zip(
        [col1, col2, col3, col4],
        [("Years Experience", "3+"), ("Projects Shipped", "10+"), ("APIs Built", "10+"), ("ETL Speed Gain", "380%")],
    ):
        with col:
            st.metric(label, val)

    st.markdown("<br>", unsafe_allow_html=True)

    # Quick skills preview
    st.markdown('<div class="section-tag">// top skills</div>', unsafe_allow_html=True)
    top_skills = ["Python", "PyTorch", "RAG", "Azure", "AWS", "Spring Boot", "SQL", "TensorFlow"]
    pills = "".join(f'<span class="skill-tag">{s}</span>' for s in top_skills)
    st.markdown(f"<div style='margin-bottom:1.5rem'>{pills}</div>", unsafe_allow_html=True)

    # Highlight cards
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""<div class="card">
            <div class="section-tag">// recent highlight</div>
            <div class="job-title">🏆 FINTECH 80 — 1st Place</div>
            <p style="color:#bbb;font-size:0.9rem;margin-top:0.4rem">
            International fintech competition representing Queen's University.
            Built an autonomous vehicle insurance underwriter using RAG & LLMs.</p>
        </div>""", unsafe_allow_html=True)

    with c2:
        st.markdown("""<div class="card">
            <div class="section-tag">// current pursuit</div>
            <div class="job-title">📚 MMA @ U of T</div>
            <p style="color:#bbb;font-size:0.9rem;margin-top:0.4rem">
            Masters of Management Analytics at the University of Toronto,
            expected graduation 2026. Azure AI Fundamentals certified.</p>
        </div>""", unsafe_allow_html=True)

# ── EXPERIENCE ────────────────────────────────────────────────────────────────
elif section == "Experience":
    st.markdown('<div class="section-tag">// work experience</div>', unsafe_allow_html=True)

    filtered = [e for e in experience if year_range[0] <= int(e["start"]) <= year_range[1]]

    if not filtered:
        st.info("No experience entries match the selected year range.")
    else:
        for job in filtered:
            with st.container():
                st.markdown(f"""
                <div class="card">
                  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:6px">
                    <div>
                      <div class="job-title">{job['role']}</div>
                      <div class="company">{job['company']} · {job['location']}</div>
                    </div>
                    <div class="date-badge">{int(job['start'])} · {job['months']} mo</div>
                  </div>
                  <ul style="margin-top:0.8rem;color:#bbb;font-size:0.88rem;padding-left:1.2rem">
                    {"".join(f"<li>{h}</li>" for h in job['highlights'])}
                  </ul>
                  <div style="margin-top:0.6rem">{"".join(f'<span class="skill-tag">{t}</span>' for t in job["tags"])}</div>
                </div>
                """, unsafe_allow_html=True)

    # Timeline chart
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-tag">// experience timeline</div>', unsafe_allow_html=True)

    timeline_df = pd.DataFrame([
        {"Role": f"{e['role']} @ {e['company']}", "Start": e["start"], "End": e["end"], "Months": e["months"]}
        for e in filtered
    ])

    if not timeline_df.empty:
        fig = px.bar(
            timeline_df,
            x="Months",
            y="Role",
            orientation="h",
            color="Months",
            color_continuous_scale=["#7b2ff7", "#00d4ff"],
            template="plotly_dark",
            title="Duration by Role (months)",
        )
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_family="Space Mono",
            coloraxis_showscale=False,
        )
        st.plotly_chart(fig, use_container_width=True)

# ── SKILLS ────────────────────────────────────────────────────────────────────
elif section == "Skills":
    st.markdown('<div class="section-tag">// skills & proficiency</div>', unsafe_allow_html=True)

    # Table of skills
    rows = []
    for cat in selected_categories:
        for skill in skills_data[cat]:
            rows.append({"Category": cat, "Skill": skill, "Proficiency (%)": skill_proficiency.get(skill, 70)})

    df = pd.DataFrame(rows)

    if df.empty:
        st.info("Select at least one category in the sidebar.")
    else:
        st.dataframe(
            df.style.background_gradient(subset=["Proficiency (%)"], cmap="PuBu"),
            use_container_width=True,
            hide_index=True,
        )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-tag">// visualised</div>', unsafe_allow_html=True)

        if chart_type == "Horizontal Bar":
            fig = px.bar(
                df.sort_values("Proficiency (%)", ascending=True),
                x="Proficiency (%)",
                y="Skill",
                color="Category",
                orientation="h",
                template="plotly_dark",
                color_discrete_sequence=px.colors.qualitative.Bold,
            )
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_family="Space Mono")
            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Radar":
            subset = df[df["Proficiency (%)"] >= 70].head(10)
            fig = go.Figure(go.Scatterpolar(
                r=subset["Proficiency (%)"].tolist() + [subset["Proficiency (%)"].iloc[0]],
                theta=subset["Skill"].tolist() + [subset["Skill"].iloc[0]],
                fill="toself",
                line_color="#7b2ff7",
                fillcolor="rgba(123,47,247,0.25)",
            ))
            fig.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                font_family="Space Mono",
            )
            st.plotly_chart(fig, use_container_width=True)

        else:  # Treemap
            fig = px.treemap(
                df,
                path=["Category", "Skill"],
                values="Proficiency (%)",
                color="Proficiency (%)",
                color_continuous_scale=["#1a1a2e", "#7b2ff7", "#00d4ff"],
                template="plotly_dark",
            )
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_family="Space Mono")
            st.plotly_chart(fig, use_container_width=True)

# ── PROJECTS ──────────────────────────────────────────────────────────────────
elif section == "Projects":
    st.markdown('<div class="section-tag">// personal projects</div>', unsafe_allow_html=True)

    display_projects = [p for p in projects if not awards_only or p["award"]]

    if not display_projects:
        st.info("No award-winning projects found. Uncheck the filter to see all projects.")
    else:
        for p in display_projects:
            award_html = f'<span class="win-badge">{p["award"]}</span>' if p["award"] else ""
            tags_html = "".join(f'<span class="skill-tag">{t}</span>' for t in p["tags"])
            st.markdown(f"""
            <div class="card">
              <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px">
                <div class="job-title">{p['name']}</div>
                {award_html}
              </div>
              <p style="color:#bbb;font-size:0.9rem;margin:0.5rem 0">{p['desc']}</p>
              <div>{tags_html}</div>
            </div>
            """, unsafe_allow_html=True)

# ── EDUCATION ─────────────────────────────────────────────────────────────────
elif section == "Education":
    st.markdown('<div class="section-tag">// education</div>', unsafe_allow_html=True)

    edu_df = pd.DataFrame(education)
    st.dataframe(edu_df, use_container_width=True, hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Cert
    st.markdown("""
    <div class="card">
      <div class="section-tag">// certification</div>
      <div class="job-title">☁️ Azure AI Fundamentals</div>
      <p style="color:#bbb;font-size:0.9rem;margin-top:0.4rem">
      Microsoft Azure AI Fundamentals — covers ML workloads, computer vision, NLP, and conversational AI on Azure.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-tag">// interests & hobbies</div>', unsafe_allow_html=True)
    hobbies = ["FinTech", "Cooking", "Traveling", "Music", "Dance", "Bouldering", "Board Games", "Blogging", "Puzzles"]
    pills = "".join(f'<span class="skill-tag">{h}</span>' for h in hobbies)
    st.markdown(f"<div>{pills}</div>", unsafe_allow_html=True)
