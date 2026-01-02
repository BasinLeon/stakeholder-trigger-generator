# BASIN::NEXUS Stakeholder Trigger Generator

Transform job descriptions into personalized outreach for every decision-maker.

![Status](https://img.shields.io/badge/STATUS-LIVE-4ade80?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/STREAMLIT-1.28+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

## 🎯 The Problem

You apply to a job. But who actually sees your application?

| Persona | What They Care About |
|---------|---------------------|
| **Recruiter** | Keywords, ATS match |
| **Hiring Manager** | Skills, proof of work |
| **VP/Director** | Business impact, metrics |
| **CEO/Founder** | Mission alignment, culture |

One cover letter doesn't work. Each stakeholder needs a different trigger.

## 💡 The Solution

Paste a job description → Get personalized triggers for each stakeholder.

### Features

- **JD Parser**: Automatically extracts company, role, keywords, compensation
- **Persona Detection**: Identifies likely stakeholders in the hiring chain
- **Trigger Generation**: Creates tailored messaging for each decision-maker
- **LinkedIn Templates**: Connection requests, follow-ups, InMails
- **Export**: JSON and Markdown for easy use

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/BasinLeon/trigger-generator.git
cd trigger-generator

# Install
pip install -r requirements.txt

# Run
streamlit run app.py
```

## 📋 Example Output

### For a "Manager, Global Sales Development" role:

**Recruiter Trigger:**
> "Built AI-augmented prospecting engine generating +133% pipeline growth; led GTM team achieving 160% YoY..."

**Hiring Manager Trigger:**
> "I built exactly what you're describing. Let me show you: executive-brief-generator.streamlit.app"

**VP Trigger:**
> "At Fudo Security, I drove 160% pipeline growth by implementing signal-based prioritization..."

**CEO Trigger:**
> "My thesis: 'Revenue is not arithmetic. It is architecture.' I've been building towards this vision..."

## 🔗 Part of BASIN::NEXUS

- [Signal Engine](https://basin-nexus.streamlit.app) — Lead scoring and prioritization
- [Executive Brief Generator](https://executive-brief-generator.streamlit.app) — McKinsey-style pipeline documents
- [The Architecture of Revenue](https://basinleon.com/2026/01/02/the-architecture-of-revenue) — Builder's thesis

## 📄 License

MIT — Built by [Leon Basin](https://basinleon.com)

---

*Signal received.*
