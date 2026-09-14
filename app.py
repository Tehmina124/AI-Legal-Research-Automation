import streamlit as st
from datetime import datetime

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI-Assisted Legal Research Automation",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# RESEARCH QUESTION
# ============================================================

RESEARCH_QUESTION = (
    "Can a working woman go to the office during the Iddat period after divorce?"
)

# ============================================================
# VERIFIED RESEARCH DATA
# ============================================================

SUPREME_COURT = [
    {
        "title": "Ibrahim Khan v. Mst. Saima Khan and others",
        "court": "Supreme Court of Pakistan",
        "case_no": "Civil Petitions No. 4657–4659 of 2022",
        "citation": "PLD 2024 Supreme Court 645; 2024 SCP 108",
        "date": "15 February 2024",
        "judge": "Justice Amin-Ud-Din Khan, Justice Ayesha A. Malik and Justice Yahya Afridi",
        "topic": "Dissolution of marriage, khula, dower and iddat maintenance",
        "direct": "No — contextual authority",
        "summary": (
            "The Supreme Court considered issues relating to dissolution "
            "of marriage, khula, dower and maintenance including maintenance "
            "for the iddat period."
        ),
        "relevance": (
            "Relevant to the Pakistani legal consequences of divorce and "
            "iddat maintenance. It does not decide whether a working woman "
            "may physically attend her office during iddat."
        ),
        "source_url": (
            "https://www.supremecourt.gov.pk/"
            "downloads_judgements/c.p._4657_2022.pdf"
        )
    }
]

HIGH_COURTS = [
    {
        "title": "Moeen Adnan Taj v. Mst. Rabia Arif and others",
        "court": "Islamabad High Court",
        "case_no": "W.P. No. 398 of 2020",
        "citation": "W.P. No. 398 of 2020",
        "date": "17 February 2022",
        "judge": "Justice Saman Rafat Imtiaz",
        "topic": "Maintenance during iddat after divorce",
        "direct": "No — contextual authority",
        "summary": (
            "The Islamabad High Court considered maintenance during iddat "
            "after divorce and discussed the relevant principles of "
            "Muhammadan Law."
        ),
        "relevance": (
            "Important Pakistani legal context concerning maintenance "
            "during iddat, but it does not establish a general rule "
            "about office attendance."
        ),
        "source_url": (
            "https://mis.ihc.gov.pk/attachments/judgements/"
            "113218/1/W.P_398_of_2020_637840574348097500.pdf"
        )
    },
    {
        "title": "Mst. Maria Munir and another v. Ghulam Haider and 2 others",
        "court": "Islamabad High Court",
        "case_no": "W.P. No. 2165 of 2020",
        "citation": "W.P. No. 2165 of 2020",
        "date": "3 February 2021",
        "judge": "Justice Fiaz Ahmad Anjum Jandran",
        "topic": "Khula, maintenance and iddat",
        "direct": "No — contextual authority",
        "summary": (
            "The case concerned dissolution/khula, maintenance and dowry. "
            "The judgment dealt with maintenance payable through the "
            "iddat period."
        ),
        "relevance": (
            "Relevant to Pakistani family-law treatment of iddat and "
            "maintenance, but it does not directly answer the office "
            "attendance question."
        ),
        "source_url": (
            "https://mis.ihc.gov.pk/attachments/judgements/"
            "119027/1/WRIT_PETITION_NO.2165_OF_2020_637486590385812046.pdf"
        )
    },
    {
        "title": "Rehan Ahmed Baig v. Mst. Sabeen Naz",
        "court": "Sindh High Court, Karachi",
        "case_no": "C.P. No. S-1011 of 2013",
        "citation": "C.P. No. S-1011 of 2013",
        "date": "1 April 2019",
        "judge": "Justice Nadeem Akhtar",
        "topic": "Dissolution/khula and maintenance during iddat",
        "direct": "No — contextual authority",
        "summary": (
            "The petition arose from a family suit involving dissolution "
            "of marriage and maintenance for the period of iddat."
        ),
        "relevance": (
            "Shows judicial treatment of maintenance during iddat in "
            "Pakistani family-law proceedings. It does not decide "
            "office attendance."
        ),
        "source_url": (
            "https://caselaw.shc.gov.pk/caselaw/view-file/"
            "MTM3OTc5Y2Ztcy1kYzgz"
        )
    },
    {
        "title": "Mst. Dr. Urooj Fatima v. Khurram Aijaz and others",
        "court": "Sindh High Court, Circuit Court Hyderabad",
        "case_no": "C.P. No. S-1858 of 2018",
        "citation": "C.P. No. S-1858 of 2018",
        "date": "20 March 2023",
        "judge": "Justice Adnan-ul-Karim Memon",
        "topic": "Maintenance and iddat",
        "direct": "No — contextual authority",
        "summary": (
            "The case concerned maintenance, dower and dowry articles. "
            "The family-law proceedings included maintenance for the "
            "wife's iddat period."
        ),
        "relevance": (
            "Relevant for Pakistani legal treatment of maintenance "
            "during iddat, but not a direct employment ruling."
        ),
        "source_url": (
            "https://caselaw.shc.gov.pk/caselaw/"
            "download-file.php?citation=Nil&doc=MTk3ODY4Y2Ztcy1kYzgz"
        )
    }
]

FATWAS = [
    {
        "title": "Can a working woman go to her office during Iddat?",
        "fatwa_number": "276/254/B=1432",
        "question_id": "30571",
        "scholar": "Not stated on published source page",
        "madhhab": "Hanafi / Deobandi",
        "institution": "Darul Ifta, Darul Uloom Deoband",
        "country": "India",
        "date": "31 August 2020",
        "topic": "Employment during Iddat",
        "direct": "Yes — directly relevant",
        "summary": (
            "The published Fatwa directly addresses a working woman's "
            "question about going to the office during iddat. The answer "
            "states that where iddat is obligatory, continuing to go to "
            "the office during iddat is not permitted according to the "
            "published response."
        ),
        "relevance": (
            "Directly relevant to the research proposition."
        ),
        "source_url": (
            "https://darulifta-deoband.com/home/en/"
            "Talaq-Divorce/30571"
        )
    },
    {
        "title": "Working for survival during Iddat",
        "fatwa_number": "1512/1312=B/1429",
        "question_id": "6811",
        "scholar": "Not stated on published source page",
        "madhhab": "Hanafi / Deobandi",
        "institution": "Darul Ifta, Darul Uloom Deoband",
        "country": "India",
        "date": "1 September 2020",
        "topic": "Employment / Necessity",
        "direct": "Yes — directly relevant",
        "summary": (
            "The published response states that where the husband does "
            "not provide maintenance and there is no other apparent "
            "means of survival, daytime work for livelihood is permitted "
            "in the circumstances described, while going out at night "
            "is not permitted."
        ),
        "relevance": (
            "Directly relevant because it addresses employment as a "
            "necessity during iddat."
        ),
        "source_url": (
            "https://darulifta-deoband.com/home/en/"
            "talaq-divorce/6811"
        )
    },
    {
        "title": "Iddat and continuing employment after divorce",
        "fatwa_number": "881/881/M=1434",
        "question_id": "45496",
        "scholar": "Not stated on published source page",
        "madhhab": "Hanafi / Deobandi",
        "institution": "Darul Ifta, Darul Uloom Deoband",
        "country": "India",
        "date": "30 August 2020",
        "topic": "Job during Iddat",
        "direct": "Yes — directly relevant",
        "summary": (
            "The published response discusses whether a divorced woman "
            "may continue her job during iddat. It states that where "
            "iddat is obligatory, going outside the home for the job "
            "during iddat is not considered correct in the circumstances "
            "described."
        ),
        "relevance": (
            "Directly relevant to the employment and iddat question."
        ),
        "source_url": (
            "https://darulifta-deoband.com/home/en/"
            "talaq-divorce/45496"
        )
    }
]

RELATED_FATWA = {
    "title": "Women working in offices and shops",
    "fatwa_number": "1347/1135=L/1429",
    "question_id": "8618",
    "scholar": "Not stated on published source page",
    "madhhab": "Hanafi / Deobandi",
    "institution": "Darul Ifta, Darul Uloom Deoband",
    "summary": (
        "This is background jurisprudential material concerning women "
        "working in offices and shops. It is not an iddat-specific "
        "Fatwa and is therefore not counted among the three direct "
        "Fatwas used for the main research proposition."
    ),
    "source_url": (
        "https://www.darulifta-deoband.com/home/en/qa/8618"
    )
}

# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>

    .stApp {
        background:
            radial-gradient(
                circle at 10% 0%,
                rgba(0, 120, 190, 0.20),
                transparent 35%
            ),
            radial-gradient(
                circle at 90% 5%,
                rgba(0, 210, 255, 0.10),
                transparent 30%
            ),
            #07111f;
    }

    .main .block-container {
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    section[data-testid="stSidebar"] {
        background: #08192d;
        border-right: 1px solid rgba(60, 210, 255, 0.20);
    }

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label {
        color: #d6e8f7 !important;
    }

    h1, h2, h3, h4 {
        color: #ffffff !important;
    }

    h1 {
        font-size: 2.6rem !important;
        font-weight: 900 !important;
    }

    h2 {
        color: #61ddff !important;
    }

    p, li {
        color: #d7e6f4 !important;
        line-height: 1.7;
    }

    div[data-testid="stMetric"] {
        background: #0d233c;
        border: 1px solid rgba(65, 213, 255, 0.24);
        border-radius: 15px;
        padding: 18px;
    }

    div[data-testid="stMetric"] label {
        color: #9bb8ce !important;
    }

    div[data-testid="stMetricValue"] {
        color: #5fe1ff !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(12, 34, 58, 0.96);
        border: 1px solid rgba(73, 204, 255, 0.18);
        border-radius: 15px;
    }

    .hero-label {
        color: #5fe1ff;
        font-size: 0.82rem;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .hero-title {
        color: white;
        font-size: 3rem;
        font-weight: 900;
        margin-bottom: 12px;
    }

    .hero-subtitle {
        color: #a9c3d8;
        font-size: 1.05rem;
        line-height: 1.7;
    }

    .question-box {
        background: #0b233b;
        border-left: 5px solid #4bdcff;
        border-radius: 14px;
        padding: 20px;
        margin: 20px 0 30px 0;
    }

    .question-label {
        color: #5fe1ff;
        font-weight: 800;
        letter-spacing: 1.5px;
        font-size: 0.8rem;
    }

    .footer {
        text-align: center;
        color: #8ea9bd;
        padding: 25px 0 10px 0;
    }

    .footer strong {
        color: #5fe1ff;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# HELPERS
# ============================================================

def filter_records(records, query):
    if not query:
        return records

    query = query.lower().strip()

    return [
        record
        for record in records
        if query in " ".join(
            str(value).lower()
            for value in record.values()
        )
    ]


def show_case(record):
    with st.container(border=True):
        st.subheader("⚖️ " + record["title"])

        st.caption(
            f"{record['court']} • {record['date']}"
        )

        st.markdown(f"**Case Number:** {record['case_no']}")
        st.markdown(f"**Citation:** {record['citation']}")
        st.markdown(f"**Judge / Bench:** {record['judge']}")
        st.markdown(f"**Topic:** {record['topic']}")

        st.info(
            f"Direct answer to office-attendance question: "
            f"{record['direct']}"
        )

        st.write(record["summary"])

        st.markdown(
            "**Research relevance:** "
            + record["relevance"]
        )

        st.link_button(
            "🔗 Open Original Judgment",
            record["source_url"]
        )


def show_fatwa(record):
    with st.container(border=True):
        st.subheader("☪️ " + record["title"])

        st.markdown(
            f"**Fatwa Number:** {record['fatwa_number']}"
        )

        st.markdown(
            f"**Question ID:** {record['question_id']}"
        )

        st.markdown(
            f"**Mufti / Scholar:** {record['scholar']}"
        )

        st.markdown(
            f"**Madhhab / Sect:** {record['madhhab']}"
        )

        st.markdown(
            f"**Dar-ul-Ifta / Madrassa:** {record['institution']}"
        )

        st.markdown(
            f"**Country:** {record['country']}"
        )

        st.markdown(
            f"**Date:** {record['date']}"
        )

        st.markdown(
            f"**Topic:** {record['topic']}"
        )

        st.success(
            f"Directness: {record['direct']}"
        )

        st.write(record["summary"])

        st.markdown(
            "**Research relevance:** "
            + record["relevance"]
        )

        st.link_button(
            "🔗 Open Original Fatwa",
            record["source_url"]
        )


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## ⚖️ Legal Research AI")
    st.caption("AI-Assisted Legal Research Automation")

    st.divider()

    page = st.radio(
        "Research Sections",
        [
            "🏠 Overview",
            "🔎 Global Search",
            "⚖️ Supreme Court",
            "🏛️ High Courts",
            "☪️ Dar-ul-Ifta Fatwas",
            "🇵🇰 Pakistani Law",
            "📚 Islamic Jurisprudence",
            "🔄 Comparative Analysis",
            "🤖 AI-Assisted Reasoning",
            "📋 Requirement Checklist",
            "📄 Final Research Report",
            "🔗 Source Directory",
            "🧪 Methodology",
            "✅ Source Verification"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 🔎 Search Research")

    search_query = st.text_input(
        "Search",
        placeholder="case, fatwa, citation..."
    )

    st.divider()

    st.caption("RESEARCH AUTHORITIES")

    st.write("⚖️ Supreme Court")
    st.write("🏛️ High Courts")
    st.write("☪️ Dar-ul-Ifta")


# ============================================================
# HERO
# ============================================================

st.markdown(
    '<div class="hero-label">⚖️ AI-ASSISTED LEGAL RESEARCH AUTOMATION</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">Iddat & Employment Research</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="hero-subtitle">
    A structured research system that separates Pakistani judicial
    authorities from Islamic jurisprudence and Fatwa opinions, while
    tracking citations, source links, relevance and comparative reasoning.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    f"""
    <div class="question-box">
        <div class="question-label">RESEARCH PROPOSITION</div>
        <div>{RESEARCH_QUESTION}</div>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# OVERVIEW
# ============================================================

if page == "🏠 Overview":

    st.header("📊 Research Dashboard")

    st.caption(
        "Source-based legal and jurisprudential research organized by authority."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Supreme Court",
        len(SUPREME_COURT),
        "verified judgment"
    )

    c2.metric(
        "High Courts",
        len(HIGH_COURTS),
        "verified judgments"
    )

    c3.metric(
        "Direct Fatwas",
        len(FATWAS),
        "directly relevant"
    )

    c4.metric(
        "Research Domains",
        "2",
        "law + jurisprudence"
    )

    st.subheader("🎯 Important Research Distinction")

    st.info(
        """
        The Pakistani judgments reviewed in this research mainly concern
        divorce, khula, maintenance and legal consequences of iddat.

        They do NOT establish a general Supreme Court or High Court rule
        specifically deciding whether a working woman may attend her office
        during iddat.

        The direct employment question is addressed more explicitly in
        the Darul Ifta Deoband Fatwa material. These Fatwas are Islamic
        jurisprudential opinions and are not Pakistani judicial precedents.
        """
    )

    st.subheader("🧭 Research Workflow")

    workflow = [
        ("01", "Question", "Define proposition"),
        ("02", "Court Research", "Supreme + High Courts"),
        ("03", "Fatwa Research", "Dar-ul-Ifta"),
        ("04", "Comparison", "Law vs jurisprudence"),
        ("05", "Reasoning", "Assess directness"),
        ("06", "Report", "Cited conclusion")
    ]

    cols = st.columns(6)

    for col, item in zip(cols, workflow):

        number, title, description = item

        with col:
            with st.container(border=True):
                st.markdown(f"### {number}")
                st.markdown(f"**{title}**")
                st.caption(description)

    st.subheader("📊 Research Coverage")

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            st.subheader("🇵🇰 Pakistani Law")
            st.write(
                "Supreme Court and High Court judgments concerning "
                "divorce, khula, iddat and maintenance."
            )
            st.caption(
                "Judicial authority • Pakistan • Family Law"
            )

    with right:
        with st.container(border=True):
            st.subheader("☪️ Islamic Jurisprudence")
            st.write(
                "Darul Ifta Deoband Fatwa opinions directly addressing "
                "employment, leaving home and necessity during iddat."
            )
            st.caption(
                "Hanafi • Deobandi • Fatwa opinions"
            )

    st.subheader("🧾 Preliminary Research Answer")

    st.success(
        """
        Based on the sources collected for this research, no direct
        Pakistani Supreme Court or High Court rule was located that
        answers the specific office-attendance question.

        The directly relevant Fatwas provide jurisprudential guidance,
        including a conditional necessity-based position in one source.

        Therefore, the answer should not be presented as a simple
        universal YES or NO under Pakistani law.
        """
    )


# ============================================================
# GLOBAL SEARCH
# ============================================================

elif page == "🔎 Global Search":

    st.header("🔎 Global Research Search")

    if not search_query:
        st.info(
            "Enter a case name, Fatwa number, citation, court or keyword "
            "in the sidebar search box."
        )
    else:

        court_records = filter_records(
            SUPREME_COURT + HIGH_COURTS,
            search_query
        )

        fatwa_records = filter_records(
            FATWAS,
            search_query
        )

        st.write(
            f"Search results for: **{search_query}**"
        )

        st.subheader(
            f"⚖️ Court Results ({len(court_records)})"
        )

        if court_records:
            for record in court_records:
                show_case(record)
        else:
            st.warning("No court result found.")

        st.subheader(
            f"☪️ Fatwa Results ({len(fatwa_records)})"
        )

        if fatwa_records:
            for record in fatwa_records:
                show_fatwa(record)
        else:
            st.warning("No Fatwa result found.")


# ============================================================
# SUPREME COURT
# ============================================================

elif page == "⚖️ Supreme Court":

    st.header("⚖️ Supreme Court of Pakistan")

    st.write(
        "Verified Supreme Court authority relevant to iddat and "
        "its legal consequences."
    )

    records = filter_records(
        SUPREME_COURT,
        search_query
    )

    for record in records:
        show_case(record)


# ============================================================
# HIGH COURTS
# ============================================================

elif page == "🏛️ High Courts":

    st.header("🏛️ High Court Research")

    st.write(
        "Verified High Court judgments providing Pakistani legal "
        "context concerning iddat and maintenance."
    )

    records = filter_records(
        HIGH_COURTS,
        search_query
    )

    for record in records:
        show_case(record)


# ============================================================
# FATWAS
# ============================================================

elif page == "☪️ Dar-ul-Ifta Fatwas":

    st.header("☪️ Dar-ul-Ifta Fatwa Research")

    st.info(
        """
        These sources are Islamic jurisprudential opinions. They are
        intentionally separated from Pakistani court judgments.
        """
    )

    records = filter_records(
        FATWAS,
        search_query
    )

    for record in records:
        show_fatwa(record)

    st.divider()

    st.subheader("📌 Background Fatwa")

    with st.container(border=True):

        st.markdown(
            f"**{RELATED_FATWA['title']}**"
        )

        st.markdown(
            f"**Fatwa Number:** {RELATED_FATWA['fatwa_number']}"
        )

        st.markdown(
            f"**Question ID:** {RELATED_FATWA['question_id']}"
        )

        st.markdown(
            f"**Mufti / Scholar:** {RELATED_FATWA['scholar']}"
        )

        st.markdown(
            f"**Madhhab:** {RELATED_FATWA['madhhab']}"
        )

        st.markdown(
            f"**Institution:** {RELATED_FATWA['institution']}"
        )

        st.write(RELATED_FATWA["summary"])

        st.link_button(
            "🔗 Open Original Fatwa",
            RELATED_FATWA["source_url"]
        )


# ============================================================
# PAKISTANI LAW
# ============================================================

elif page == "🇵🇰 Pakistani Law":

    st.header("🇵🇰 Pakistani Legal Position")

    st.info(
        """
        The reviewed Pakistani cases establish legal context around
        divorce, khula and maintenance during iddat.

        No direct Supreme Court or High Court rule was located in this
        research dataset that specifically determines whether a working
        woman may attend her office during iddat.
        """
    )

    st.subheader("Key Findings")

    findings = [
        "Iddat has recognized legal consequences after divorce.",
        "Pakistani courts consider maintenance during the iddat period.",
        "The reviewed cases do not establish a general workplace-attendance rule.",
        "The direct employment issue appears more explicitly in the Fatwa material.",
        "Fatwa opinions must not be represented as Pakistani case law."
    ]

    for finding in findings:
        st.write("• " + finding)

    st.subheader("⚖️ Judicial Evidence")

    for record in SUPREME_COURT + HIGH_COURTS:

        with st.container(border=True):

            st.markdown(
                f"**{record['title']}**"
            )

            st.caption(
                f"{record['court']} • {record['citation']}"
            )

            st.write(record["relevance"])

            st.link_button(
                "Open Judgment",
                record["source_url"]
            )


# ============================================================
# ISLAMIC JURISPRUDENCE
# ============================================================

elif page == "📚 Islamic Jurisprudence":

    st.header("📚 Islamic Jurisprudence")

    st.info(
        """
        The following material represents published Fatwa opinions from
        Darul Ifta, Darul Uloom Deoband. These opinions are presented
        separately from Pakistani judicial authorities.
        """
    )

    st.subheader("☪️ Hanafi / Deobandi Material")

    for record in FATWAS:
        show_fatwa(record)

    st.warning(
        """
        Important: The published pages used in this research do not
        identify an individual Mufti/Scholar by name. The application
        therefore records this fact rather than inventing a scholar name.
        """
    )


# ============================================================
# COMPARATIVE ANALYSIS
# ============================================================

elif page == "🔄 Comparative Analysis":

    st.header("🔄 Comparative Analysis")

    st.subheader("🇵🇰 Pakistani Law")

    st.write(
        """
        The collected Pakistani judgments primarily concern the legal
        consequences of divorce and iddat, particularly maintenance.
        They do not directly establish a general office-attendance rule.
        """
    )

    st.subheader("☪️ Islamic Jurisprudence")

    st.write(
        """
        The Darul Ifta Deoband material directly discusses employment
        and leaving home during iddat. The published answers are
        circumstance-sensitive.
        """
    )

    st.subheader("📊 Evidence Comparison")

    comparison = [
        [
            "Authority",
            "Type",
            "Direct Office Question?",
            "Research Role"
        ],
        [
            "Supreme Court",
            "Pakistani judicial",
            "No",
            "Legal context"
        ],
        [
            "High Courts",
            "Pakistani judicial",
            "No",
            "Legal context"
        ],
        [
            "Fatwa 276/254/B=1432",
            "Hanafi / Deobandi",
            "Yes",
            "Direct employment question"
        ],
        [
            "Fatwa 1512/1312=B/1429",
            "Hanafi / Deobandi",
            "Yes",
            "Necessity / livelihood"
        ],
        [
            "Fatwa 881/881/M=1434",
            "Hanafi / Deobandi",
            "Yes",
            "Employment during iddat"
        ]
    ]

    st.table(comparison)

    st.warning(
        """
        A Fatwa and a Pakistani judicial judgment have different
        institutional status. They must not be treated as interchangeable
        authorities.
        """
    )


# ============================================================
# AI ASSISTED REASONING
# ============================================================

elif page == "🤖 AI-Assisted Reasoning":

    st.header("🤖 AI-Assisted Reasoning")

    st.subheader("01 — Proposition Identification")

    st.write(RESEARCH_QUESTION)

    st.subheader("02 — Authority Classification")

    st.write(
        """
        The system separates the evidence into two domains:

        • Pakistani judicial authorities
        • Islamic jurisprudential / Fatwa authorities
        """
    )

    st.subheader("03 — Directness Assessment")

    st.write(
        """
        The court decisions are contextual sources concerning divorce,
        iddat and maintenance.

        The three main Fatwas directly address employment, leaving home
        or livelihood during iddat.
        """
    )

    st.subheader("04 — Conflict / Qualification Detection")

    st.write(
        """
        The Fatwa material is not identical in wording or outcome.
        One directly addresses office attendance, while another discusses
        daytime work where livelihood becomes necessary because maintenance
        is unavailable.
        """
    )

    st.subheader("05 — AI-Assisted Synthesis")

    st.success(
        """
        The strongest defensible research conclusion is:

        Pakistani judicial authorities reviewed here do not establish a
        general office-attendance rule during iddat.

        The Darul Ifta Deoband sources directly address the question from
        a Hanafi / Deobandi jurisprudential perspective and include
        circumstance-based qualifications.
        """
    )

    st.subheader("06 — Research Safety Check")

    st.warning(
        """
        This is an AI-assisted research synthesis, not legal advice and
        not an independent Fatwa. Original judgments and Fatwa pages
        should be checked before relying on the conclusion.
        """
    )


# ============================================================
# REQUIREMENT CHECKLIST
# ============================================================

elif page == "📋 Requirement Checklist":

    st.header("📋 Professor Requirement Checklist")

    st.write(
        "This page maps the application directly to the requested test task."
    )

    checklist = [
        ("Research proposition", "✅ Completed"),
        ("Supreme Court decisions", "✅ 1 verified judgment"),
        ("High Court decisions", "✅ 4 verified judgments"),
        ("Relevant Fatwas", "✅ 3 directly relevant Fatwas"),
        ("Fatwa number", "✅ Included"),
        ("Mufti / Scholar name", "⚠️ Not stated where source page does not identify one"),
        ("Sect / Madhhab", "✅ Hanafi / Deobandi"),
        ("Madrassa / Dar-ul-Ifta", "✅ Darul Uloom Deoband"),
        ("Original source links", "✅ Included"),
        ("Citation / case identifiers", "✅ Included"),
        ("Pakistani law distinction", "✅ Included"),
        ("Islamic jurisprudence distinction", "✅ Included"),
        ("Comparative analysis", "✅ Included"),
        ("AI-assisted reasoning", "✅ Included"),
        ("Final research report", "✅ Downloadable"),
        ("Methodology", "✅ Included"),
        ("Source verification", "✅ Included"),
    ]

    for requirement, status in checklist:

        with st.container(border=True):

            c1, c2 = st.columns([3, 1])

            with c1:
                st.write(requirement)

            with c2:
                st.write(status)

    st.success(
        """
        Research structure is aligned with the professor's requested
        legal-research test task.
        """
    )


# ============================================================
# FINAL RESEARCH REPORT
# ============================================================

elif page == "📄 Final Research Report":

    st.header("📄 Final Research Report")

    report = f"""
AI-ASSISTED LEGAL RESEARCH AUTOMATION
=====================================

RESEARCH PROPOSITION
--------------------
{RESEARCH_QUESTION}

RESEARCH DATE
-------------
{datetime.now().strftime("%d %B %Y")}

============================================================
1. EXECUTIVE SUMMARY
============================================================

This research examines whether a working woman may go to the office
during the iddat period after divorce.

The research separates:

A. Pakistani judicial authorities
B. Islamic jurisprudence / Fatwa opinions

The Pakistani judgments reviewed concern divorce, khula, iddat and
maintenance. They do not establish a general Supreme Court or High
Court rule specifically deciding office attendance during iddat.

The Darul Ifta Deoband material directly addresses employment and
leaving home during iddat.

============================================================
2. SUPREME COURT OF PAKISTAN
============================================================

"""

    for record in SUPREME_COURT:

        report += f"""
Case:
{record['title']}

Case Number:
{record['case_no']}

Citation:
{record['citation']}

Date:
{record['date']}

Judge / Bench:
{record['judge']}

Topic:
{record['topic']}

Directness:
{record['direct']}

Relevance:
{record['relevance']}

Original Source:
{record['source_url']}

"""

    report += """
============================================================
3. HIGH COURTS
============================================================

"""

    for record in HIGH_COURTS:

        report += f"""
Case:
{record['title']}

Court:
{record['court']}

Case Number:
{record['case_no']}

Citation:
{record['citation']}

Date:
{record['date']}

Judge:
{record['judge']}

Topic:
{record['topic']}

Directness:
{record['direct']}

Relevance:
{record['relevance']}

Original Source:
{record['source_url']}

"""

    report += """
============================================================
4. DAR-UL-IFTAS / FATWAS
============================================================

"""

    for record in FATWAS:

        report += f"""
Title:
{record['title']}

Fatwa Number:
{record['fatwa_number']}

Question ID:
{record['question_id']}

Mufti / Scholar:
{record['scholar']}

Madhhab:
{record['madhhab']}

Institution:
{record['institution']}

Date:
{record['date']}

Topic:
{record['topic']}

Relevance:
{record['relevance']}

Original Source:
{record['source_url']}

"""

    report += """
============================================================
5. COMPARATIVE ANALYSIS
============================================================

The Pakistani judicial cases reviewed concern legal consequences of
divorce and iddat, particularly maintenance.

The Darul Ifta Deoband sources directly address employment and leaving
home during iddat.

The two categories have different institutional status and must not
be conflated.

The Fatwa material also demonstrates that circumstances matter.
One published source addresses office attendance generally, while
another discusses livelihood necessity where maintenance is unavailable.

============================================================
6. CONCLUSION
============================================================

The Pakistani Supreme Court and High Court authorities reviewed in
this research do not establish a general rule specifically permitting
or prohibiting office attendance during iddat.

The Darul Ifta Deoband material directly addresses the issue from a
Hanafi / Deobandi jurisprudential perspective.

The published Fatwas contain circumstance-based guidance.

Accordingly:

1. Pakistani case law reviewed:
   No direct general workplace rule found.

2. Islamic jurisprudence:
   Direct guidance exists.

3. Circumstances matter:
   The published Fatwa material includes a necessity-based qualification.

4. Authority distinction:
   Pakistani judicial law and Fatwa opinions must be reported separately.

============================================================
7. SCHOLAR NAME VERIFICATION
============================================================

The published Darul Ifta webpages used in this research do not
display an individual Mufti / Scholar name.

The research therefore records:

"Not stated on published source page"

No scholar name has been invented.

============================================================
8. LIMITATIONS
============================================================

The absence of a directly relevant judgment in this research dataset
does not prove that no such judgment exists anywhere.

A broader subscription legal database search could identify additional
authorities.

============================================================
9. DISCLAIMER
============================================================

This application is an AI-assisted legal research prototype.

It is not legal advice.

Original judgments and Fatwa publications should be independently
reviewed before professional or personal reliance.

Prepared by:
Tehmina Anwar
"""

    st.download_button(
        "📥 Download Complete Research Report",
        data=report,
        file_name="AI_Assisted_Legal_Research_Report.txt",
        mime="text/plain"
    )

    st.divider()

    st.subheader("📄 Report Preview")

    st.text(report)


# ============================================================
# SOURCE DIRECTORY
# ============================================================

elif page == "🔗 Source Directory":

    st.header("🔗 Source Directory")

    st.subheader("⚖️ Supreme Court Sources")

    for record in SUPREME_COURT:

        with st.container(border=True):

            st.markdown(
                f"**{record['title']}**"
            )

            st.caption(record["citation"])

            st.link_button(
                "Open Original Judgment",
                record["source_url"]
            )

    st.subheader("🏛️ High Court Sources")

    for record in HIGH_COURTS:

        with st.container(border=True):

            st.markdown(
                f"**{record['title']}**"
            )

            st.caption(record["citation"])

            st.link_button(
                "Open Original Judgment",
                record["source_url"]
            )

    st.subheader("☪️ Fatwa Sources")

    for record in FATWAS:

        with st.container(border=True):

            st.markdown(
                f"**{record['title']}**"
            )

            st.caption(
                f"Fatwa: {record['fatwa_number']}"
            )

            st.link_button(
                "Open Original Fatwa",
                record["source_url"]
            )

    st.info(
        """
        Original source links are provided so the researcher can
        independently verify each authority.
        """
    )


# ============================================================
# METHODOLOGY
# ============================================================

elif page == "🧪 Methodology":

    st.header("🧪 Research Methodology")

    st.subheader("1. Define the proposition")

    st.write(RESEARCH_QUESTION)

    st.subheader("2. Separate authority types")

    st.write(
        """
        Pakistani judicial sources are separated from Islamic
        jurisprudential sources.
        """
    )

    st.subheader("3. Identify relevant judgments")

    st.write(
        """
        Supreme Court and High Court judgments concerning divorce,
        khula, iddat and maintenance were classified as contextual
        legal authorities.
        """
    )

    st.subheader("4. Identify direct Fatwas")

    st.write(
        """
        Darul Ifta Deoband publications directly addressing employment,
        leaving home or livelihood during iddat were classified as
        direct jurisprudential sources.
        """
    )

    st.subheader("5. Relevance classification")

    st.write(
        """
        Each source is classified as either direct or contextual
        depending on whether it answers the office-attendance proposition.
        """
    )

    st.subheader("6. Citation tracking")

    st.write(
        """
        Each authority contains a case/Fatwa identifier and original
        source URL.
        """
    )

    st.subheader("7. Comparative reasoning")

    st.write(
        """
        The system compares judicial law and jurisprudential opinions
        without treating them as the same type of authority.
        """
    )

    st.subheader("8. Limitation")

    st.warning(
        """
        This is a research prototype. A broader legal database search
        may identify additional judgments or authorities.
        """
    )


# ============================================================
# SOURCE VERIFICATION
# ============================================================

elif page == "✅ Source Verification":

    st.header("✅ Source Verification")

    st.success(
        "Source records contain original-source URLs for independent verification."
    )

    st.subheader("⚖️ Court Sources")

    for record in SUPREME_COURT + HIGH_COURTS:

        st.write(
            f"**{record['title']}**"
        )

        st.caption(
            f"{record['court']} • {record['citation']} • {record['date']}"
        )

        st.link_button(
            "Verify Original Judgment",
            record["source_url"]
        )

    st.subheader("☪️ Fatwa Sources")

    for record in FATWAS:

        st.write(
            f"**{record['title']}**"
        )

        st.caption(
            f"Fatwa {record['fatwa_number']} • "
            f"Question ID {record['question_id']}"
        )

        st.link_button(
            "Verify Original Fatwa",
            record["source_url"]
        )

    st.divider()

    st.warning(
        """
        Verification principle:

        If a source does not state an individual scholar's name,
        the application records "Not stated on published source page"
        rather than guessing or fabricating a name.
        """
    )


# ============================================================
# SEARCH STATUS
# ============================================================

if search_query:

    st.divider()

    st.caption(
        f"🔎 Search active: {search_query}"
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        ⚖️ <strong>AI-Assisted Legal Research Automation</strong><br>
        Research proposition: Iddat & Employment<br>
        Cited research prototype • Pakistani Law + Islamic Jurisprudence<br>
        Created by <strong>Tehmina Anwar</strong>
    </div>
    """,
    unsafe_allow_html=True
)