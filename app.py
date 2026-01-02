"""
BASIN::NEXUS Stakeholder Trigger Generator
Transform job descriptions into personalized outreach for every decision-maker.
"""

import streamlit as st
from datetime import datetime
import re
import json

# Page config
st.set_page_config(
    page_title="Trigger Generator | BASIN::NEXUS",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium dark theme CSS - Commercial Grade
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap');
    
    :root {
        --bg-dark: #0a0a0f;
        --bg-card: #12121a;
        --accent-purple: #667eea;
        --accent-indigo: #764ba2;
        --text-primary: #ffffff;
        --text-secondary: #a1a1aa;
        --border-subtle: #27272a;
    }
    
    * { font-family: 'Inter', -apple-system, sans-serif; }
    
    .stApp {
        background: linear-gradient(180deg, #0a0a0f 0%, #0d0d14 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Premium Header */
    .nexus-header {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 16px;
        padding: 2rem 2.5rem;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }
    
    .nexus-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #667eea, #764ba2, #ec4899);
    }
    
    .nexus-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 0.75rem;
    }
    
    .nexus-logo-icon {
        width: 44px;
        height: 44px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
    }
    
    .nexus-logo-text {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #a1a1aa;
        letter-spacing: 2px;
    }
    
    .nexus-title {
        font-size: 2.25rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        line-height: 1.2;
    }
    
    .nexus-subtitle {
        font-size: 1rem;
        color: #a1a1aa;
        margin-top: 0.5rem;
    }
    
    .version-badge {
        position: absolute;
        top: 1.5rem;
        right: 1.5rem;
        background: rgba(102, 126, 234, 0.15);
        color: #667eea;
        padding: 0.35rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        border: 1px solid rgba(102, 126, 234, 0.3);
    }
    
    /* Metrics Grid */
    .metrics-row {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    
    .metric-card {
        flex: 1;
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.25rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .metric-label {
        font-size: 0.75rem;
        color: #71717a;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 0.25rem;
    }
    
    /* Persona cards - enhanced */
    .persona-card {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.08) 0%, rgba(118, 75, 162, 0.05) 100%);
        border: 1px solid rgba(102, 126, 234, 0.25);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
    }
    
    .persona-header {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin-bottom: 1rem;
    }
    
    .persona-icon { font-size: 1.5rem; }
    
    .persona-title {
        color: #e2e8f0;
        font-size: 1.2rem;
        font-weight: 600;
        margin: 0;
    }
    
    .persona-subtitle {
        color: #71717a;
        font-size: 0.85rem;
    }
    
    /* Trigger content */
    .trigger-content {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 10px;
        padding: 1.25rem;
        margin-top: 0.75rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #e2e8f0;
        line-height: 1.7;
    }
    
    /* Keywords */
    .keyword-tag {
        display: inline-block;
        background: rgba(72, 187, 120, 0.15);
        color: #48bb78;
        padding: 0.3rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 0.25rem;
        font-weight: 500;
        border: 1px solid rgba(72, 187, 120, 0.3);
    }
    
    /* Stakeholder badges */
    .stakeholder-grid {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
        margin: 1.5rem 0;
    }
    
    .stakeholder-badge {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid rgba(102, 126, 234, 0.3);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        text-align: center;
        min-width: 130px;
        transition: all 0.2s ease;
    }
    
    .stakeholder-badge:hover {
        border-color: rgba(102, 126, 234, 0.6);
        transform: translateY(-2px);
    }
    
    .stakeholder-badge-icon { font-size: 1.75rem; margin-bottom: 0.5rem; }
    
    .stakeholder-badge-label {
        color: #e2e8f0;
        font-size: 0.85rem;
        font-weight: 500;
    }
    
    /* LinkedIn template */
    .linkedin-box {
        background: linear-gradient(135deg, rgba(10, 102, 194, 0.15) 0%, rgba(10, 102, 194, 0.08) 100%);
        border: 1px solid rgba(10, 102, 194, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
    }
    
    .char-count {
        color: #71717a;
        font-size: 0.8rem;
        text-align: right;
        margin-top: 0.5rem;
    }
    
    .char-count.over { color: #fc8181; }
    
    /* Buttons - premium */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #5a67d8 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.875rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 14px rgba(102, 126, 234, 0.25) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4) !important;
    }
    
    /* Footer - premium */
    .footer {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        margin-top: 2rem;
    }
    
    .footer a {
        color: #667eea;
        text-decoration: none;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .metrics-row { flex-direction: column; }
        .stakeholder-grid { flex-direction: column; }
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# JD PARSER
# ============================================================================

def parse_job_description(jd_text):
    """Extract key information from a job description."""
    
    # Extract company name (look for common patterns)
    company_patterns = [
        r"(?:at|@|for)\s+([A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]+)?)",
        r"^([A-Z][a-zA-Z]+)\s+is\s+(?:on a mission|seeking|looking)",
    ]
    company = "Company"
    for pattern in company_patterns:
        match = re.search(pattern, jd_text[:500])
        if match:
            company = match.group(1)
            break
    
    # Extract role title
    role_patterns = [
        r"(?:Title|Position|Role):\s*(.+?)(?:\n|$)",
        r"^(.+?(?:Manager|Director|Lead|Engineer|Marketer|Specialist).+?)(?:\n|$)",
    ]
    role = "Role"
    for pattern in role_patterns:
        match = re.search(pattern, jd_text[:300], re.MULTILINE)
        if match:
            role = match.group(1).strip()
            break
    
    # Extract key requirements/keywords
    keywords = []
    keyword_patterns = [
        r"AI[\s-](?:augmented|powered|driven)",
        r"Salesforce",
        r"CRM",
        r"pipeline",
        r"revenue",
        r"SDR",
        r"GTM",
        r"B2B",
        r"SaaS",
        r"(?:product\s+)?marketing",
        r"sales\s+(?:development|operations)",
        r"forecasting",
        r"coaching",
        r"leadership",
        r"cross-functional",
        r"data-driven",
        r"automation",
        r"LLM|AI|ML",
        r"Streamlit|Python",
        r"healthcare|healthtech",
    ]
    
    for pattern in keyword_patterns:
        if re.search(pattern, jd_text, re.IGNORECASE):
            # Clean up the matched keyword
            match = re.search(pattern, jd_text, re.IGNORECASE)
            if match:
                keywords.append(match.group(0))
    
    # Extract compensation
    comp_match = re.search(r"\$[\d,]+(?:K|k|,000)?\s*[-–]\s*\$[\d,]+(?:K|k|,000)?", jd_text)
    compensation = comp_match.group(0) if comp_match else "Not specified"
    
    # Extract location
    location_patterns = [
        r"Location[:\s]+([A-Za-z\s,]+?)(?:\n|$)",
        r"(Remote|Hybrid|On-site)",
        r"(San\s+(?:Francisco|Mateo|Jose)|NYC|New\s+York|Seattle|Austin)",
    ]
    location = "Not specified"
    for pattern in location_patterns:
        match = re.search(pattern, jd_text, re.IGNORECASE)
        if match:
            location = match.group(1).strip()
            break
    
    # Detect company size/stage signals
    is_startup = any(word in jd_text.lower() for word in ["startup", "fast-paced", "high-growth", "equity", "early-stage"])
    is_enterprise = any(word in jd_text.lower() for word in ["enterprise", "fortune 500", "global", "established"])
    
    return {
        "company": company,
        "role": role,
        "keywords": list(set(keywords)),
        "compensation": compensation,
        "location": location,
        "is_startup": is_startup,
        "is_enterprise": is_enterprise,
        "raw_text": jd_text
    }

# ============================================================================
# PERSONA DETECTOR
# ============================================================================

def detect_stakeholders(parsed_jd):
    """Identify likely stakeholders based on role and company signals."""
    
    role_lower = parsed_jd["role"].lower()
    
    stakeholders = []
    
    # Always include recruiter
    stakeholders.append({
        "type": "recruiter",
        "icon": "👤",
        "title": "Recruiter / TA",
        "priority": "Keywords & ATS",
        "likely_title": "Talent Acquisition Partner"
    })
    
    # Hiring manager depends on role
    if "manager" in role_lower or "lead" in role_lower:
        stakeholders.append({
            "type": "hiring_manager",
            "icon": "👔",
            "title": "Hiring Manager",
            "priority": "Proof of Skills",
            "likely_title": "Director or VP"
        })
    else:
        stakeholders.append({
            "type": "hiring_manager",
            "icon": "👔",
            "title": "Hiring Manager",
            "priority": "Proof of Skills",
            "likely_title": "Manager or Senior Manager"
        })
    
    # VP/Director for senior roles
    if any(word in role_lower for word in ["senior", "manager", "lead", "director"]):
        stakeholders.append({
            "type": "vp",
            "icon": "🎯",
            "title": "VP / Director",
            "priority": "Business Impact",
            "likely_title": "VP of Sales/Marketing/Ops"
        })
    
    # CEO/Founder for startups
    if parsed_jd["is_startup"]:
        stakeholders.append({
            "type": "executive",
            "icon": "🚀",
            "title": "CEO / Founder",
            "priority": "Mission & Culture",
            "likely_title": "Co-founder or CEO"
        })
    
    return stakeholders

# ============================================================================
# TRIGGER GENERATOR
# ============================================================================

def generate_triggers(parsed_jd, stakeholders, user_profile):
    """Generate personalized triggers for each stakeholder."""
    
    triggers = {}
    
    keywords = parsed_jd["keywords"]
    company = parsed_jd["company"]
    role = parsed_jd["role"]
    
    # Recruiter trigger - ATS optimization
    triggers["recruiter"] = {
        "keywords": keywords,
        "ats_bullet": f"Built AI-augmented prospecting engine generating +133% pipeline growth; led GTM team achieving {user_profile['pipeline_growth']} YoY; proficient in {', '.join(keywords[:5])}.",
        "resume_tips": [
            "Include exact keywords from JD",
            "Quantify achievements with numbers",
            "Match job title language"
        ]
    }
    
    # Hiring Manager trigger - Already Doing The Work
    triggers["hiring_manager"] = {
        "demo_script": f"""I'm already doing this work. Let me show you.

While most candidates will tell you what they *could* do at {company}, I'm here to show you what I'm *actively building* right now.

Your JD describes {role.lower()}. Here's my live production system:

→ **Signal Engine:** Scoring leads in real-time across 4 pillars
→ **Brief Generator:** Auto-generating McKinsey-style executive briefs  
→ **Trigger Generator:** (This tool) Creating persona-specific outreach at scale

All running. All open source. All driving results: +133% pipeline, +350% conversion.

I didn't wait for a job to start doing the job. I built the job.""",
        "already_doing": [
            f"Building AI-powered GTM systems (exactly what {company} needs)",
            "Scoring leads with signal-based prioritization",
            "Generating executive briefs for sales conversations",
            "Creating repeatable, scalable outreach workflows"
        ],
        "proof_links": [
            "https://executive-brief-generator.streamlit.app",
            "https://github.com/BasinLeon/executive-brief-generator",
            "https://basin-nexus.streamlit.app"
        ]
    }
    
    # VP trigger - Already Running This Playbook
    triggers["vp"] = {
        "roi_story": f"""I'm not proposing a strategy — I'm showing you results from one I'm already running.

**What I'm actively doing (today, not hypothetically):**

1. Running a signal-based lead scoring engine (4 pillars: Intent, Fit, Timing, Access)
2. Auto-generating executive briefs for every qualified account
3. Building stakeholder-specific outreach at scale (like this tool)

**Results from my active playbook:**
• {user_profile['pipeline_growth']} pipeline growth YoY
• +133% increase in qualified opportunities  
• +350% improvement in interview conversion
• $10M+ pipeline generated

This isn't a deck. It's a deployed system. I'm doing this work right now — I'd just rather be doing it for {company}.""",
        "active_work": [
            "Signal-based lead scoring (live)",
            "Executive brief automation (live)", 
            "Stakeholder trigger generation (live)",
            "AI-augmented prospecting workflows (live)"
        ],
        "metrics": [
            f"{user_profile['pipeline_growth']} Pipeline Growth",
            "+133% Qualified Opportunities",
            "+350% Interview Conversion",
            "$10M+ Pipeline Generated"
        ]
    }
    
    # Executive trigger - Building The Same Vision
    triggers["executive"] = {
        "mission_hook": f"""We're building the same thing.

You're solving [their mission] from the product side. I'm solving it from the GTM side. Same vision, different angle.

I didn't wait for permission. I built BASIN::NEXUS — a complete AI-powered revenue architecture:
• Signal Engine that scores and prioritizes opportunities
• Brief Generator that preps executives for every conversation  
• Trigger Generator that creates persona-specific outreach

It's live. It's open source. It's working.

My thesis: "Revenue is not arithmetic. It is architecture."

You're looking for someone who can build GTM systems that scale. I'm already building them. Let's compare notes.""",
        "thesis_quote": '"Revenue is not arithmetic. It is architecture."',
        "vision_alignment": [
            "Building signal-based systems (not volume-based)",
            "Shipping working products (not just strategies)",
            "Open sourcing everything (builder transparency)",
            "Proving concepts before pitching them"
        ],
        "builder_proof": [
            "12,000+ lines of code shipped",
            "16 public repositories",
            "6 live Streamlit apps",
            "1 published thesis"
        ]
    }
    
    # LinkedIn outreach - Active Positioning
    triggers["linkedin"] = {
        "connection_request": f"Hi [Name] — I'm currently building what {company} is hiring for. Live demo: executive-brief-generator.streamlit.app. Would love to compare notes. - Leon",
        "follow_up": f"Thanks for connecting! I noticed {company} is focused on [area from JD]. I'm actively building AI-powered GTM tools that solve this — here's one running now: executive-brief-generator.streamlit.app. Worth a quick look?",
        "inmail": f"""Hi [Name],

I'll skip the pitch — I'm already doing the work {company} is hiring for.

Your JD describes [key requirement]. Here's my live system:
→ executive-brief-generator.streamlit.app (AI brief generation)
→ github.com/BasinLeon (12,000+ lines shipped)

I'm not asking for a chance. I'm showing you the receipts.

15 minutes to demo?

— Leon

P.S. My thesis on why this works: basinleon.com/thesis"""
    }
    
    return triggers

# ============================================================================
# USER PROFILE (hardcoded for now)
# ============================================================================

USER_PROFILE = {
    "name": "Leon Basin",
    "email": "lbasin23@gmail.com",
    "pipeline_growth": "160%",
    "achievements": [
        "160% Pipeline Growth YoY",
        "$10M+ Pipeline Generated",
        "+133% Qualified Opportunities",
        "+350% Interview Conversion"
    ],
    "proof_links": {
        "demo": "https://executive-brief-generator.streamlit.app",
        "github": "https://github.com/BasinLeon",
        "thesis": "https://basinleon.com/2026/01/02/the-architecture-of-revenue",
        "signal_engine": "https://basin-nexus.streamlit.app"
    }
}

# ============================================================================
# MAIN APP
# ============================================================================

def main():
    # Premium Header
    st.markdown("""
    <div class="nexus-header">
        <div class="version-badge">v2.0</div>
        <div class="nexus-logo">
            <div class="nexus-logo-icon">🎯</div>
            <span class="nexus-logo-text">BASIN :: NEXUS</span>
        </div>
        <h1 class="nexus-title">Stakeholder Trigger Generator</h1>
        <p class="nexus-subtitle">Transform job descriptions into persona-based outreach triggers</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Metrics Row
    st.markdown("""
    <div class="metrics-row">
        <div class="metric-card">
            <div class="metric-value">4</div>
            <div class="metric-label">Personas</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">JD→</div>
            <div class="metric-label">Auto Parse</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">LI</div>
            <div class="metric-label">Templates</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">📥</div>
            <div class="metric-label">Export</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 📋 How It Works")
        st.markdown("""
        1. Paste a job description
        2. View detected stakeholders
        3. Get personalized triggers for each
        4. Export and use in outreach
        """)
        
        st.markdown("---")
        st.markdown("### 🔗 Your Assets")
        st.markdown(f"**Demo:** [Brief Generator]({USER_PROFILE['proof_links']['demo']})")
        st.markdown(f"**GitHub:** [BasinLeon]({USER_PROFILE['proof_links']['github']})")
        st.markdown(f"**Thesis:** [Revenue Architecture]({USER_PROFILE['proof_links']['thesis']})")
        
        st.markdown("---")
        st.markdown("### 📊 Your Stats")
        for achievement in USER_PROFILE["achievements"]:
            st.markdown(f"• {achievement}")
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 📄 Paste Job Description")
        jd_input = st.text_area(
            "Job Description",
            height=400,
            placeholder="Paste the full job description here...",
            label_visibility="collapsed"
        )
        
        generate_btn = st.button("🎯 Generate Triggers", use_container_width=True)
    
    with col2:
        if generate_btn and jd_input:
            # Parse JD
            parsed = parse_job_description(jd_input)
            
            # Show parsed info
            st.markdown("### 🔍 Detected Information")
            st.markdown(f"**Company:** {parsed['company']}")
            st.markdown(f"**Role:** {parsed['role']}")
            st.markdown(f"**Location:** {parsed['location']}")
            st.markdown(f"**Compensation:** {parsed['compensation']}")
            
            # Keywords
            st.markdown("**Keywords:**")
            keyword_html = " ".join([f'<span class="keyword-tag">{kw}</span>' for kw in parsed['keywords'][:10]])
            st.markdown(f'<div>{keyword_html}</div>', unsafe_allow_html=True)
        elif not jd_input:
            st.markdown("### 👈 Paste a job description to get started")
            st.markdown("The tool will automatically detect:")
            st.markdown("- Company and role")
            st.markdown("- Key requirements and keywords")
            st.markdown("- Likely stakeholders in the hiring process")
            st.markdown("- Personalized triggers for each decision-maker")
    
    # Generate triggers section
    if generate_btn and jd_input:
        parsed = parse_job_description(jd_input)
        stakeholders = detect_stakeholders(parsed)
        triggers = generate_triggers(parsed, stakeholders, USER_PROFILE)
        
        st.markdown("---")
        
        # Stakeholder badges
        st.markdown("### 👥 Detected Stakeholders")
        badge_html = '<div class="stakeholder-grid">'
        for s in stakeholders:
            badge_html += f'''
            <div class="stakeholder-badge">
                <div class="stakeholder-badge-icon">{s["icon"]}</div>
                <div class="stakeholder-badge-label">{s["title"]}</div>
            </div>
            '''
        badge_html += '</div>'
        st.markdown(badge_html, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Trigger sections
        st.markdown("### 🎯 Personalized Triggers")
        
        # Recruiter
        with st.expander("👤 Recruiter Trigger — ATS Optimization", expanded=True):
            st.markdown("**Keywords to Include:**")
            keyword_html = " ".join([f'<span class="keyword-tag">{kw}</span>' for kw in triggers['recruiter']['keywords'][:8]])
            st.markdown(f'<div>{keyword_html}</div>', unsafe_allow_html=True)
            
            st.markdown("**ATS-Optimized Bullet:**")
            st.code(triggers['recruiter']['ats_bullet'], language=None)
            
            st.markdown("**Resume Tips:**")
            for tip in triggers['recruiter']['resume_tips']:
                st.markdown(f"• {tip}")
        
        # Hiring Manager
        with st.expander("👔 Hiring Manager Trigger — Already Doing The Work", expanded=True):
            st.markdown("**Demo Script:**")
            st.markdown(f'<div class="trigger-content">{triggers["hiring_manager"]["demo_script"]}</div>', unsafe_allow_html=True)
            
            st.markdown("**What I'm Already Doing:**")
            for item in triggers['hiring_manager']['already_doing']:
                st.markdown(f"✅ {item}")
            
            st.markdown("**Proof Links:**")
            for link in triggers['hiring_manager']['proof_links']:
                st.markdown(f"• [{link}]({link})")
        
        # VP
        with st.expander("🎯 VP/Director Trigger — Active Playbook Results", expanded=False):
            st.markdown("**ROI Story:**")
            st.markdown(f'<div class="trigger-content">{triggers["vp"]["roi_story"]}</div>', unsafe_allow_html=True)
            
            st.markdown("**Currently Running:**")
            for work in triggers['vp']['active_work']:
                st.markdown(f"🔄 {work}")
            
            st.markdown("**Results:**")
            for metric in triggers['vp']['metrics']:
                st.markdown(f"📊 **{metric}**")
        
        # Executive
        with st.expander("🚀 CEO/Founder Trigger — Building The Same Vision", expanded=False):
            st.markdown("**Mission Hook:**")
            st.markdown(f'<div class="trigger-content">{triggers["executive"]["mission_hook"]}</div>', unsafe_allow_html=True)
            
            st.markdown(f"**Thesis Quote:** *{triggers['executive']['thesis_quote']}*")
            
            st.markdown("**Vision Alignment:**")
            for item in triggers['executive']['vision_alignment']:
                st.markdown(f"🎯 {item}")
            
            st.markdown("**Builder Proof:**")
            for proof in triggers['executive']['builder_proof']:
                st.markdown(f"🔧 {proof}")
        
        # LinkedIn
        with st.expander("💼 LinkedIn Outreach Templates", expanded=False):
            st.markdown("**Connection Request (300 chars):**")
            conn_req = triggers['linkedin']['connection_request']
            st.code(conn_req, language=None)
            char_class = "over" if len(conn_req) > 300 else ""
            st.markdown(f'<p class="char-count {char_class}">{len(conn_req)}/300 characters</p>', unsafe_allow_html=True)
            
            st.markdown("**Follow-Up Message:**")
            st.code(triggers['linkedin']['follow_up'], language=None)
            
            st.markdown("**InMail Template:**")
            st.code(triggers['linkedin']['inmail'], language=None)
        
        # Export
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Export as JSON
            export_data = {
                "parsed_jd": {k: v for k, v in parsed.items() if k != "raw_text"},
                "stakeholders": stakeholders,
                "triggers": triggers,
                "generated_at": datetime.now().isoformat()
            }
            st.download_button(
                "📥 Export JSON",
                json.dumps(export_data, indent=2),
                file_name=f"triggers_{parsed['company'].lower().replace(' ', '_')}.json",
                mime="application/json"
            )
        
        with col2:
            # Copy all triggers
            all_triggers_text = f"""
# Triggers for {parsed['company']} - {parsed['role']}

## Recruiter (ATS)
{triggers['recruiter']['ats_bullet']}

## Hiring Manager (Demo Script)
{triggers['hiring_manager']['demo_script']}

## VP/Director (ROI Story)
{triggers['vp']['roi_story']}

## CEO/Founder (Mission)
{triggers['executive']['mission_hook']}

## LinkedIn Connection Request
{triggers['linkedin']['connection_request']}
"""
            st.download_button(
                "📋 Export Markdown",
                all_triggers_text,
                file_name=f"triggers_{parsed['company'].lower().replace(' ', '_')}.md",
                mime="text/markdown"
            )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class="footer">
        <strong>BASIN::NEXUS</strong> | Stakeholder Trigger Generator<br>
        Built by <a href="https://basinleon.com">Leon Basin</a> | 
        <a href="https://github.com/BasinLeon">GitHub</a> | 
        <a href="https://basinleon.com/2026/01/02/the-architecture-of-revenue">Thesis</a>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
