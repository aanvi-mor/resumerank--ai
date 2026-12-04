
import streamlit as st
import PyPDF2
import re

st.set_page_config(page_title="ResumeRank AI by Aanvi", page_icon="💼", layout="wide")

st.markdown("""
<style>
html, body { font-family: 'Inter', sans-serif; background: #FAFAF8; }
.navbar { background: white; padding: 14px 6px; border-bottom: 1px solid #EDEDED; display: flex; justify-content: space-between; align-items: center; }
.navbar a { color: #555; font-size: 14px; font-weight: 600; text-decoration: none; margin-left: 26px; }
.navbar a.active { color: #0A66C2; border-bottom: 2px solid #0A66C2; padding-bottom: 6px; }
.logo { font-size: 21px; font-weight: 800; color: #1A1A1A; }
.logo span { color: #0A66C2; }
.logo small { font-size: 10px; color: #888; font-weight: 600; }
.cta { background: #0A66C2 !important; color: white !important; padding: 9px 18px !important; border-radius: 100px !important; }
.hero { background: #EEF5FF; padding: 50px 20px 40px 20px; border: 1px solid #E3EDFF; border-radius: 20px; }
.hero h1 { font-size: 48px !important; line-height: 1.05; color: #111 !important; font-weight: 800; }
.hero h1 span { color: #0A66C2; }
.card { background: white; padding: 24px; border-radius: 16px; border: 1px solid #EDEDED; margin-bottom: 14px; }
.step { background: white; padding: 24px; border-radius: 16px; border: 1px solid #EDEDED; margin-bottom: 16px; border-left: 6px solid #0A66C2; }
.step-green { border-left-color: #0E7A3E !important; }
.step-red { border-left-color: #D93025 !important; }
.step-purple { border-left-color: #7C3AED !important; }
.step-orange { border-left-color: #FF9900 !important; }
.step-blue { border-left-color: #4285F4 !important; }
.badge { background: #EEF5FF; color: #0A66C2; padding: 6px 12px; border-radius: 100px; font-size: 13px; font-weight: 600; margin: 4px 2px; display: inline-block; }
.badge-miss { background: #FFF1F1; color: #D93025; padding: 6px 12px; border-radius: 100px; font-size: 13px; font-weight: 600; margin: 4px 2px; display: inline-block; }
.badge-good { background: #EAF7EE; color: #137333; padding: 6px 12px; border-radius: 100px; font-size: 13px; font-weight: 600; margin: 4px 2px; display: inline-block; }
.company-text { color: #666; font-size: 14px; font-weight: 600; text-decoration: none; margin-right: 20px; }
.footer { background: white; color: #666; padding: 35px 30px; border-radius: 18px; margin-top: 50px; border: 1px solid #EDEDED; }
div[data-testid="stButton"] > button { background: #0A66C2 !important; color: white !important; border-radius: 100px !important; padding: 13px !important; font-weight: 600 !important; border: none !important; }
</style>
""", unsafe_allow_html=True)

COMPANIES = {
    "Google / Product": {
        "emoji": "Google", "color": "#4285F4", "light": "#E8F0FE",
        "tagline": "Think Different - Build Big",
        "about": "Google ko topper nahi, problem solver chahiye.",
        "skills": ["python", "java", "dsa", "algorithms", "system", "design", "communication", "problem", "solving", "sql"],
        "must_have": ["DSA", "System Design", "GitHub Projects", "LeetCode"],
        "checks": ["GitHub Link hai?", "DSA / LeetCode mentioned?", "2+ Tech Projects?", "Problem Solving likha hai?"],
        "roles": ["Software Intern - 1 Lakh/month", "Product Analyst - 80k/month"],
        "interview": "Step 1: Online Test - Step 2: DSA Round - Step 3: System Design - Step 4: HR",
        "tip": "Resume me Maine kya banaya likho, Maine kya padha nahi.",
        "extra_label": "Your GitHub Profile Link",
        "extra_placeholder": "https://github.com/aanvi-mor",
        "extra_hint": "Google ke liye GitHub = Resume.",
        "prev_year": [
            "2025 - Reverse Linked List + Two Sum",
            "2024 - Design Instagram Feed",
            "2023 - Merge Two Sorted Arrays",
        ],
        "learn": [
            "LeetCode - 1 Question Daily (30 Days)",
            "System Design Primer - Free Notes",
            "Build 1 Clone Project",
        ],
        "improve_line": "Built a To-Do App using Python + SQL, 100+ users ne use kiya"
    },
    "Amazon / Flipkart": {
        "emoji": "Amazon", "color": "#FF9900", "light": "#FFF4E0",
        "tagline": "Customer First - Move Fast",
        "about": "Amazon ko Leadership Principles chahiye.",
        "skills": ["python", "java", "sql", "aws", "data", "structures", "communication", "leadership", "customer"],
        "must_have": ["Leadership Example", "Customer Impact", "AWS Basics", "SQL + DSA"],
        "checks": ["Leadership word hai?", "Customer / Result likha hai?", "AWS / Cloud hai?", "Numbers me result hai?"],
        "roles": ["SDE Intern - 80k/month", "Operations Analyst - 45k/month"],
        "interview": "Step 1: Aptitude - Step 2: Coding - Step 3: Leadership - Step 4: Bar Raiser",
        "tip": "Har point aise likho - Maine X kiya, jisse Y fayda hua",
        "extra_label": "One Leadership Example",
        "extra_placeholder": "e.g. College fest me 20 log ki team lead ki",
        "extra_hint": "Amazon ko leader chahiye, sirf coder nahi.",
        "prev_year": [
            "2025 - Tell me a time you led a team",
            "2024 - SQL - Find 2nd Highest Salary",
            "2023 - DSA - Merge Intervals",
        ],
        "learn": [
            "AWS Cloud Practitioner - Free Course",
            "SQL Practice - HackerRank",
            "Leadership Stories - 3 Stories Taiyaar Karo",
        ],
        "improve_line": "Led a team of 5, event me 200+ students aaye, 30% cost bachaya"
    },
    "TCS / Infosys / Wipro": {
        "emoji": "TCS", "color": "#7C3AED", "light": "#F3EFFF",
        "tagline": "Strong Basics - Clear Communication",
        "about": "TCS ko reliable banda chahiye. Basics clear + Communication achha.",
        "skills": ["python", "java", "sql", "communication", "teamwork", "aptitude", "excel", "dbms"],
        "must_have": ["Communication", "DBMS + SQL", "Aptitude", "Training / Certificate"],
        "checks": ["Communication likha hai?", "DBMS / SQL hai?", "Training / Certificate hai?", "CGPA / Marks likhe hain?"],
        "roles": ["System Engineer - 3.5 LPA", "Support Engineer - 3 LPA"],
        "interview": "Step 1: NQT Test - Step 2: Technical - Step 3: HR",
        "tip": "TCS me English + DBMS yaad kar lo, 70% selection wahi se hota hai.",
        "extra_label": "Your Communication Level",
        "extra_placeholder": "e.g. 7/10 - Thodi hesitation hoti hai",
        "extra_hint": "TCS me Communication = Selection.",
        "prev_year": [
            "2025 - Aptitude - Time and Work",
            "2024 - DBMS - Normalization + SQL Join",
            "2023 - Java OOPs - Inheritance",
        ],
        "learn": [
            "DBMS - 1 Week Crash Course",
            "Aptitude - RS Aggarwal Daily 20 Qs",
            "English Speaking - 10 Min Daily",
        ],
        "improve_line": "Completed Python + DBMS Training, built Student Management System"
    },
    "Marketing / HR / Zomato": {
        "emoji": "Zomato", "color": "#E23744", "light": "#FFECEE",
        "tagline": "Creativity - Content - Connection",
        "about": "Zomato me degree se zyada creativity, LinkedIn, content dikhta hai.",
        "skills": ["communication", "excel", "marketing", "social", "media", "content", "teamwork", "presentation", "english", "canva"],
        "must_have": ["LinkedIn Active", "Canva Portfolio", "Content / Reels", "Communication"],
        "checks": ["LinkedIn Active hai?", "Canva / Content hai?", "Social Media likha hai?", "Presentation Skill hai?"],
        "roles": ["Marketing Intern - 25k/month", "HR Intern - 20k/month", "Social Media Intern - 22k/month"],
        "interview": "Step 1: Portfolio - Step 2: Creative Task - Step 3: Face-to-Face Talk",
        "tip": "Zomato me Resume se zyada LinkedIn + Instagram dekhte hain.",
        "extra_label": "Your Instagram / Portfolio Link",
        "extra_placeholder": "https://instagram.com/aanvi.creates",
        "extra_hint": "Zomato me Portfolio hi Resume hai.",
        "prev_year": [
            "2025 - Zomato ke liye 1 Funny Campaign Banao",
            "2024 - 1 Reel Idea for New Burger Launch",
            "2023 - How will you increase followers in 1 month?",
        ],
        "learn": [
            "Canva - 7 Days Design Challenge",
            "LinkedIn - Roz 1 Post (30 Days)",
            "Content Writing - 5 Captions Daily",
        ],
        "improve_line": "Managed Instagram page, 1 month me 500+ followers badhaye via Reels"
    },
    "Bank / Finance": {
        "emoji": "Bank", "color": "#0E7A3E", "light": "#EAF7EE",
        "tagline": "Accuracy - Trust - Numbers",
        "about": "Bank ko galti na karne wala banda chahiye. Excel, Tally, saaf record.",
        "skills": ["excel", "tally", "finance", "accounting", "communication", "analytical", "sql"],
        "must_have": ["Excel Advanced", "Tally Prime", "Accounting Basics", "Typing Speed"],
        "checks": ["Excel likha hai?", "Tally hai?", "Finance / Accounting hai?", "Numbers accurate hain?"],
        "roles": ["Bank Intern - 18k/month", "Finance Analyst - 35k/month"],
        "interview": "Step 1: Aptitude + Banking GK - Step 2: Excel Test - Step 3: HR",
        "tip": "Bank me Excel + Tally certificate hai to interview pakka hai.",
        "extra_label": "Your Excel / Tally Certificate Details",
        "extra_placeholder": "e.g. Tally Prime Certificate - 2025",
        "extra_hint": "Bank me certificate = direct shortlist.",
        "prev_year": [
            "2025 - Excel VLOOKUP + Pivot Table Test",
            "2024 - Banking GK - RBI ke Functions",
            "2023 - Tally Journal Entry + Balance Sheet",
        ],
        "learn": [
            "Excel - VLOOKUP, Pivot, Formulas (1 Week)",
            "Tally Prime - Full Course",
            "Banking Awareness - Daily 10 Terms",
        ],
        "improve_line": "Maintained accounts in Tally, Excel me monthly report banaya, 0 errors"
    },
}

page = st.query_params.get("page", "Home")
selected = st.query_params.get("company", "Google / Product")
if selected not in COMPANIES:
    selected = "Google / Product"

def nav_link(label, target):
    cls = "active" if page == target else ""
    return '<a class="' + cls + '" href="?page=' + target + '">' + label + '</a>'

nav_html = '<div class="navbar"><div class="logo">ResumeRank <span>AI</span><br><small>BY AANVI</small></div><div>' + nav_link("Home", "Home") + nav_link("Features", "Features") + nav_link("Companies", "Companies") + nav_link("About", "About") + '<a class="cta" href="?page=Home">Check Score</a></div></div>'
st.markdown(nav_html, unsafe_allow_html=True)

if page == "Features":
    st.markdown("## Features")
    st.markdown("<div class='card'>1. Resume ATS Check<br>2. LinkedIn Enhancer<br>3. Company-Wise Score<br>4. Question Paper + Practice<br>5. Skill Develop Roadmap</div>", unsafe_allow_html=True)
    st.markdown("<br><a href='?page=Home'>Back to Home</a>", unsafe_allow_html=True)
    st.stop()

if page == "Companies":
    st.markdown("## Companies - Har Company Kya Maangti Hai?")
    for cname, cdata in COMPANIES.items():
        emoji = cdata["emoji"]
        about = cdata["about"]
        must = ", ".join(cdata["must_have"])
        jobs = ", ".join(cdata["roles"])
        interview = cdata["interview"]
        short = cname.split("/")[0]
        html = "<div class='card'><h3>" + emoji + " " + cname + "</h3><p>" + about + "</p><b>Must Have:</b> " + must + "<br><b>Jobs:</b> " + jobs + "<br><b>Interview:</b> " + interview + "<br><br><a href='?page=Home&company=" + cname + "'>Check Score for " + short + "</a></div>"
        st.markdown(html, unsafe_allow_html=True)
    st.markdown("<br><a href='?page=Home'>Back to Home</a>", unsafe_allow_html=True)
    st.stop()

if page == "About":
    st.markdown("## About - Ye Website Kisne Banayi?")
    st.markdown("<div class='card'><h3>Hi, Main Aanvi Hoon!</h3><p>Ye website maine banayi hai - Aanvi Mor - taaki students ko pata chale ki recruiter unko kaise dekhta hai.</p><p><b>Contact:</b> hello@resumerank.ai | Ghaziabad, India</p></div>", unsafe_allow_html=True)
    st.markdown("<br><a href='?page=Home'>Back to Home</a>", unsafe_allow_html=True)
    st.stop()

st.markdown("""
<div class="hero">
  <div style="font-size:12px; font-weight:700; color:#0A66C2;">TRUSTED BY 12,400+ STUDENTS - BY AANVI</div>
  <h1>Ek baar upload karo.<br>Har company ka <span>score pao.</span></h1>
  <p><b>Resume bolega, LinkedIn chamkega, aur naukri khud chal ke aayegi.</b><br>Apna Resume + LinkedIn daalo - hum batayenge kya badalna hai, kya likhna hai.</p>
</div>
""", unsafe_allow_html=True)
st.write("")
st.markdown("<div><a class='company-text' href='?page=Home&company=Google / Product'>Google</a><a class='company-text' href='?page=Home&company=Amazon / Flipkart'>Amazon</a><a class='company-text' href='?page=Home&company=TCS / Infosys / Wipro'>TCS</a><a class='company-text' href='?page=Home&company=Bank / Finance'>HDFC Bank</a><a class='company-text' href='?page=Home&company=Marketing / HR / Zomato'>Zomato</a></div>", unsafe_allow_html=True)

comp_info = COMPANIES[selected]
comp_emoji = comp_info["emoji"]
comp_tagline = comp_info["tagline"]
comp_about = comp_info["about"]
comp_must = ", ".join(comp_info["must_have"])
comp_interview = comp_info["interview"]
st.markdown("### Check Score - " + comp_emoji + " " + selected)
st.markdown("<div class='card'><b>" + comp_tagline + "</b><br>" + comp_about + "<br><br><b>Is Company Ko Ye Chahiye:</b> " + comp_must + "<br><b>Interview:</b> " + comp_interview + "</div>", unsafe_allow_html=True)

left, right = st.columns([1.1, 1])
with left:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("#### Your Profile - For " + selected)
    name = st.text_input("Write Your Full Name", placeholder="e.g. Aanvi Mor")
    uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"])
    linkedin_url = st.text_input("Your LinkedIn Profile Link", placeholder="https://linkedin.com/in/aanvi-mor")
    linkedin_text = st.text_area("Your LinkedIn About / Headline", placeholder="Write about yourself...", height=110)
    extra_label = comp_info["extra_label"]
    extra_ph = comp_info["extra_placeholder"]
    extra_hint = comp_info["extra_hint"]
    extra_answer = st.text_input(extra_label + " - Only for " + selected, placeholder=extra_ph)
    st.caption(extra_hint)
    st.markdown("</div>", unsafe_allow_html=True)
with right:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("#### Choose Your Dream Company")
    company_list = list(COMPANIES.keys())
    company = st.selectbox("Select Company", company_list, index=company_list.index(selected))
    job_title = st.text_input("Your Dream Job Role", placeholder="e.g. Software Intern")
    job_desc = st.text_area("Paste Job Description (Optional)", placeholder="Paste job description...", height=140)
    st.markdown("</div>", unsafe_allow_html=True)

st.write("")
check = st.button("Show My Full Report")

if check:
    resume_text = ""
    if uploaded_file:
        reader = PyPDF2.PdfReader(uploaded_file)
        for p in reader.pages:
            resume_text += p.extract_text() or ""
    full = (resume_text + " " + linkedin_text + " " + extra_answer).lower()
    linkedin_only = linkedin_text.lower()
    resume_only = resume_text.lower()
    comp = COMPANIES[company]
    comp_skills = comp["skills"]
    comp_roles = comp["roles"]
    comp_tip = comp["tip"]
    comp_interview2 = comp["interview"]
    comp_color = comp["color"]
    comp_learn = comp["learn"]
    comp_prev = comp["prev_year"]
    comp_improve = comp["improve_line"]
    extra = []
    if job_desc:
        stop = {"we", "are", "looking", "for", "the", "and", "with", "you", "will", "have", "has", "this", "that", "role", "job", "need", "needs", "good", "strong", "ability", "work", "team", "experience", "skills", "skill", "must"}
        extra = [re.sub(r'[^a-z]', '', w.lower()) for w in job_desc.split()]
        extra = list(set([w for w in extra if len(w) > 2 and w not in stop]))
    all_needed = list(set(comp_skills + extra))
    matched = [w for w in all_needed if w in full]
    missing = [w for w in all_needed if w not in full]
    score = int((len(matched) / len(all_needed)) * 100) if all_needed else 0
    unique_checks = {}
    for chk in comp["checks"]:
        words = [w for w in re.findall(r'[a-z]+', chk.lower()) if len(w) > 3]
        unique_checks[chk] = any(w in full for w in words) if words else False
    linkedin_checks = {"Headline / About likha hai": len(linkedin_text) > 50, "Skills mentioned": any(s in linkedin_only for s in comp_skills[:5]) if linkedin_only else False, "LinkedIn URL diya": bool(linkedin_url), "Projects / Internship": any(w in linkedin_only for w in ["project", "intern", "experience"]) if linkedin_only else False}
    linkedin_score = int((sum(linkedin_checks.values()) / len(linkedin_checks)) * 100)
    resume_checks = {"Email hai": "@" in resume_only, "Phone hai": bool(re.search(r'\d{10}', resume_only)), "Skills section": "skill" in resume_only, "Project / Experience": any(w in resume_only for w in ["project", "intern", "experience"])}
    resume_score = int((sum(resume_checks.values()) / len(resume_checks)) * 100)

    st.markdown("---")
    display_name = name if name else "Dost"
    st.markdown("## " + display_name + " - Tumhari Report (Step by Step)")

    if score >= 70:
        verdict = "Apply Karo! Tum ready ho."
    elif score >= 45:
        verdict = "Thoda Improve Karo, phir Apply Karo."
    else:
        verdict = "Pehle neeche wale Steps fix karo."
    jobs_text = ", ".join(comp_roles)
    step1 = "<div class='step step-blue'><h3>STEP 1 - Tumhara Score Kya Hai?</h3><div style='font-size:44px; font-weight:800; color:" + comp_color + ";'>" + str(score) + "% Match - " + company + "</div><p>Resume Score: <b>" + str(resume_score) + "%</b> | LinkedIn Score: <b>" + str(linkedin_score) + "%</b></p><p><b>Verdict:</b> " + verdict + "</p><p><b>Jobs:</b> " + jobs_text + "</p></div>"
    st.markdown(step1, unsafe_allow_html=True)

    comp_about2 = comp["about"]
    must_list = comp["must_have"]
    badges = ""
    for m in must_list:
        badges += "<span class='badge'>" + m + "</span> "
    step2 = "<div class='step'><h3>STEP 2 - " + company + " Kya Maangti Hai?</h3><p>" + comp_about2 + "</p><p><b>Is Company Ko Ye Chahiye:</b></p><p>" + badges + "</p><p><b>Tip:</b> " + comp_tip + "</p></div>"
    st.markdown(step2, unsafe_allow_html=True)

    st.markdown("<div class='step step-green'><h3>STEP 3 - Resume Me Tumhara Kya SAHI Hai</h3><p>Ye cheezein sahi hain, inko mat hatana:</p></div>", unsafe_allow_html=True)
    if matched:
        good_html = ""
        for w in matched:
            good_html += "<span class='badge-good'>" + w + "</span> "
        st.markdown(good_html, unsafe_allow_html=True)
    else:
        st.write("Abhi koi skill match nahi hui. Step 4 dekho.")
    st.write("")
    st.markdown("<b>ATS Checklist - Sahi Hai:</b>")
    for k, v in resume_checks.items():
        if v:
            st.write("OK " + k + " - Sahi hai")
    st.write("")

    st.markdown("<div class='step step-red'><h3>STEP 4 - Resume Me Kya GALAT / KAMI Hai Aur Kya ENHANCE Karo</h3><p>Ye cheezein nahi hain, isliye score kam hai:</p></div>", unsafe_allow_html=True)
    if missing:
        miss_html = ""
        for w in missing:
            miss_html += "<span class='badge-miss'>" + w + "</span> "
        st.markdown(miss_html, unsafe_allow_html=True)
    else:
        st.write("Koi kami nahi!")
    st.write("")
    st.markdown("<b>ATS Checklist - Galat Hai:</b>")
    for k, v in resume_checks.items():
        if not v:
            st.write("X " + k + " - Isko fix karo")
    st.write("")
    st.markdown("**Resume Me Ye Line Add Karo (Copy Karo):**")
    st.code(comp_improve, language="text")
    for w in missing[:3]:
        st.code("Skilled in " + w + " with practical project experience", language="text")
    st.write("")

    st.markdown("<div class='step step-purple'><h3>STEP 5 - LinkedIn Me Kya ENHANCE Karo</h3></div>", unsafe_allow_html=True)
    for k, v in linkedin_checks.items():
        if v:
            st.write("OK Sahi hai - " + k)
        else:
            st.write("X Enhance karo - " + k)
    st.write("")
    st.write("**New Headline - Copy Karke LinkedIn Pe Daalo:**")
    if matched:
        top3 = ", ".join([m.capitalize() for m in matched[:3]])
    else:
        top3 = "Aspiring Fresher"
    role_text = job_title if job_title else comp_roles[0]
    st.code(role_text + " | " + top3 + " | Open to Opportunities", language="text")
    st.write("**About Me Add Karo:**")
    if missing:
        miss3 = ", ".join(missing[:3])
    else:
        miss3 = "learning"
    st.code("I am passionate about " + miss3 + ". Looking for opportunities in " + company + ".", language="text")
    st.write("")

    st.markdown("<div class='step step-orange'><h3>STEP 6 - Skill Me Kya DEVELOP Karo + Kahan Se Padho</h3></div>", unsafe_allow_html=True)
    for s in comp_learn:
        st.write("Yes " + s)
    st.write("")
    st.write("**Yahan Se Padho:** Google / YouTube pe search karo - Free courses mil jayenge. LeetCode / HackerRank - Daily 1 question.")
    st.write("")

    st.markdown("<div class='step'><h3>STEP 7 - " + company + " Ka Selection Procedure Kya Hai?</h3><p><b>" + comp_interview2 + "</b></p></div>", unsafe_allow_html=True)

    st.markdown("<div class='step step-blue'><h3>STEP 8 - Pichle Saal " + company + " Ne Kis Base Pe Questions Puche?</h3></div>", unsafe_allow_html=True)
    for q in comp_prev:
        st.write("- " + q)
    st.write("")
    st.write("Kaise Padho? In questions ko copy karke YouTube / Google pe search karo, full solution mil jayega.")
    st.write("")

    st.markdown("<div class='step'><h3>STEP 9 - Har Company Ka Score Compare Karo</h3></div>", unsafe_allow_html=True)
    for cname2, cdata2 in COMPANIES.items():
        cs = cdata2["skills"]
        cm = [w for w in cs if w in full]
        cscore = int((len(cm) / len(cs)) * 100) if cs else 0
        st.write("**" + cdata2["emoji"] + " " + cname2 + "** - " + str(cscore) + "%")
        st.progress(cscore)

st.markdown("""
<div class="footer">
  <h4>ResumeRank AI</h4>
  <p>Crafted with love by Aanvi Mor<br>Ghaziabad, India | hello@resumerank.ai</p>
  <p>2026 ResumeRank AI - Designed and Built by Aanvi Mor - Ye Mera Project Hai</p>
</div>
""", unsafe_allow_html=True)