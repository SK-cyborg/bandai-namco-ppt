import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Bandai Namco Holdings",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for clean spacing, readable metrics, smooth scrolling, and un-squashed layout
st.markdown("""
<style>
    html {
        scroll-behavior: smooth;
    }
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #FF0055, #FF7700, #FFCC00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.25rem;
        line-height: 1.2;
    }
    .hero-sub {
        font-size: 1.2rem;
        color: #a0aab5;
        margin-bottom: 1.5rem;
    }
    .section-header {
        font-size: 2.1rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #FF0055, #FF7700, #FFCC00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-top: 0.5rem;
        margin-bottom: 0.2rem;
        line-height: 1.2;
    }
    .section-sub {
        font-size: 1.05rem;
        color: #a0aab5;
        margin-bottom: 1.25rem;
        border-bottom: 1px solid #2b313e;
        padding-bottom: 0.6rem;
    }
    .card {
        background-color: #161b22;
        border-left: 5px solid #FF0055;
        padding: 1.15rem 1.3rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.25);
    }
    .card-orange {
        background-color: #161b22;
        border-left: 5px solid #FF7700;
        padding: 1.15rem 1.3rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    .card-green {
        background-color: #161b22;
        border-left: 5px solid #00CC88;
        padding: 1.15rem 1.3rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    .card-red {
        background-color: #161b22;
        border-left: 5px solid #FF4B4B;
        padding: 1.15rem 1.3rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    .quiz-box {
        background-color: #161b22;
        border: 1px solid #2b313e;
        border-left: 5px solid #FF7700;
        padding: 0.95rem 1.2rem;
        border-radius: 8px;
        margin-bottom: 0.6rem;
    }
    .nav-link {
        display: block;
        padding: 0.45rem 0.7rem;
        margin-bottom: 0.3rem;
        border-radius: 6px;
        background-color: #161b22;
        color: #fafafa !important;
        text-decoration: none !important;
        font-size: 0.92rem;
        border-left: 3px solid #FF0055;
    }
    .nav-link:hover {
        background-color: #21262d;
        border-left-color: #FFCC00;
    }
    /* Prevent metric label, value, and delta truncation */
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] > div,
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] > div,
    [data-testid="stMetricDelta"],
    [data-testid="stMetricDelta"] > div {
        white-space: normal !important;
        overflow: visible !important;
        text-overflow: clip !important;
        max-width: 100% !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.45rem !important;
        line-height: 1.25 !important;
    }
    [data-testid="stMetricDelta"] {
        font-size: 0.82rem !important;
        line-height: 1.3 !important;
    }
    [data-testid="stMetric"] {
        background-color: #161b22;
        border: 1px solid #2b313e;
        border-radius: 8px;
        padding: 0.9rem 1rem;
        min-height: 125px;
    }
</style>
""", unsafe_allow_html=True)

QUIZ_QUESTIONS = [
    {
        "q": "1. What core strategy drives Bandai Namco across toys, video games, anime, music, and amusement?",
        "options": [
            "The IP Axis Strategy",
            "The Direct-Only Retail Model",
            "The Single-Platform Studio Model",
            "The Hardware-First Strategy"
        ],
        "answer": "The IP Axis Strategy",
        "topic": "Bandai Namco Overview"
    },
    {
        "q": "2. When was Bandai Namco Holdings formed through the merger of Bandai and Namco?",
        "options": [
            "March 15, 1998",
            "Sept 29, 2005",
            "January 1, 2010",
            "August 12, 2001"
        ],
        "answer": "Sept 29, 2005",
        "topic": "Background & Key Metrics"
    },
    {
        "q": "3. Where is Bandai Namco Holdings headquartered?",
        "options": [
            "Shibuya, Tokyo",
            "Minato, Tokyo",
            "Osaka, Japan",
            "Irvine, California"
        ],
        "answer": "Minato, Tokyo",
        "topic": "Background & Key Metrics"
    },
    {
        "q": "4. Which business unit accounts for the largest share (~48%) of Bandai Namco's revenue breakdown?",
        "options": [
            "Amusement Facilities",
            "Visual & Music",
            "Toys & Hobby",
            "Digital Games"
        ],
        "answer": "Toys & Hobby",
        "topic": "Background & Key Metrics"
    },
    {
        "q": "5. Where is Bandai Namco Holdings USA's regional headquarters located?",
        "options": [
            "Irvine, California",
            "Austin, Texas",
            "Seattle, Washington",
            "New York, New York"
        ],
        "answer": "Irvine, California",
        "topic": "Global Operations"
    },
    {
        "q": "6. Which Chinese manufacturer is specifically highlighted as a competitor to Tamashii Nations?",
        "options": [
            "Zhongdong Toys (ZD Toys)",
            "Xiaomi Robotics",
            "BYD Hobby",
            "DJI Collectibles"
        ],
        "answer": "Zhongdong Toys (ZD Toys)",
        "topic": "Child Companies & Competition"
    },
    {
        "q": "7. Which subsidiary focuses on meaningful employment for people with disabilities?",
        "options": [
            "Bandai Namco Will Inc.",
            "Bandai Namco Filmworks",
            "Bandai Namco Music Live",
            "MegaHouse"
        ],
        "answer": "Bandai Namco Will Inc.",
        "topic": "Social Impacts"
    },
    {
        "q": "8. What is Bandai Namco's long-term target for Scope 1 & 2 carbon emissions?",
        "options": [
            "Net Zero by 2030",
            "Net Zero by 2040",
            "Net Zero by 2050",
            "50% cut by 2060"
        ],
        "answer": "Net Zero by 2050",
        "topic": "Environmental Impacts"
    },
    {
        "q": "9. What precision manufacturing process is used at the Bandai Hobby Center in Shizuoka?",
        "options": [
            "Laser sintering on metal runners",
            "Multi-color injection molding without glue or paint",
            "Hand-carved resin casting only",
            "3D filament printing in retail stores"
        ],
        "answer": "Multi-color injection molding without glue or paint",
        "topic": "Technological Innovations"
    },
    {
        "q": "10. Which challenge involves tightening consumer protection rules on randomized in-game mechanics?",
        "options": [
            "Regulatory scrutiny on gacha & loot boxes",
            "Elimination of physical packaging",
            "Decline of digital storefronts",
            "Over-reliance on paper manuals"
        ],
        "answer": "Regulatory scrutiny on gacha & loot boxes",
        "topic": "Challenges & Conclusion"
    }
]

# Session State Initialization
if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

def reset_quiz():
    st.session_state.quiz_answers = {}
    st.session_state.quiz_submitted = False
    for idx in range(len(QUIZ_QUESTIONS)):
        st.session_state[f"q_radio_{idx}"] = None

# Sidebar Quick-Jump Navigation (Single Page)
with st.sidebar:
    st.title("🎮 Bandai Namco")
    st.caption("Single-Page Interactive Presentation")
    st.markdown("---")
    st.markdown("""
        <a class="nav-link" href="#overview">1. Overview & IP Axis</a>
        <a class="nav-link" href="#background">2. Background & Scale</a>
        <a class="nav-link" href="#operations">3. Global Operations</a>
        <a class="nav-link" href="#subsidiaries">4. Child Companies & Rivals</a>
        <a class="nav-link" href="#economic">5. Economic Impacts</a>
        <a class="nav-link" href="#social">6. Social Impacts</a>
        <a class="nav-link" href="#environmental">7. Environmental Impacts</a>
        <a class="nav-link" href="#innovation">8. Tech Innovations</a>
        <a class="nav-link" href="#challenges">9. Challenges & Conclusion</a>
        <a class="nav-link" href="#quiz">10. End Quiz (10 Questions)</a>
        <a class="nav-link" href="#summary">11. Presentation & Quiz Summary</a>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SECTION 1: OVERVIEW
# ---------------------------------------------------------
st.markdown('<div id="overview"></div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Bandai Namco Holdings Inc.</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">A Global Entertainment & Intellectual Property Transnational Corporation</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.25, 1], gap="large")
with col1:
    st.markdown("""
    <div class="card">
        <h3>Global Entertainment Powerhouse</h3>
        <p><strong>Bandai Namco Holdings Inc.</strong> is one of the world's largest entertainment transnational corporations (TNCs). Operating across Asia, North America, and Europe, it leads global pop culture through its <strong>"IP Axis Strategy"</strong>—leveraging franchises (such as <em>Gundam</em>, <em>Dragon Ball</em>, <em>Pac-Man</em>, and <em>Elden Ring</em>) simultaneously across toys, video games, anime, music, and amusement.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card-orange">
        <h4>Core Pillars of the IP Axis Strategy</h4>
        <ul>
            <li><strong>Toys & Hobby:</strong> Plastic model kits, collector figures, capsule toys, and trading cards.</li>
            <li><strong>Digital Games:</strong> Console, PC, and mobile blockbusters across global markets.</li>
            <li><strong>Visual & Music:</strong> Anime studios, soundtracks, live concerts, and events.</li>
            <li><strong>Amusement:</strong> Arcades, indoor venues, and retail experience hubs.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 2: BACKGROUND & KEY METRICS
# ---------------------------------------------------------
st.markdown('<div id="background"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">2. Background Information & Scale</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Corporate profile, financial performance, and core business units</div>', unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4, gap="medium")
with m1:
    st.metric("Founded", "Sept 29, 2005", "Bandai '50 + Namco '55")
with m2:
    st.metric("Headquarters", "Minato, Tokyo", "Japan")
with m3:
    st.metric("Revenue", "¥1.35 Trillion", "~$8.59B USD (FY26)")
with m4:
    st.metric("Workforce", "11,345+ Core", "+13,800 Temp/Retail")

st.markdown("")
col1, col2 = st.columns([1.15, 1], gap="large")
with col1:
    st.markdown("""
    <div class="card">
        <h4>Corporate Evolution</h4>
        <ul>
            <li><strong>Predecessors:</strong> Formed through the 2005 management integration of Japanese toy giant <strong>Bandai</strong> (founded 1950) and arcade/video game pioneer <strong>Namco</strong> (founded 1955).</li>
            <li><strong>Global Reach:</strong> Over 60 consolidated subsidiaries operating across Japan, the Americas, Europe, and Asia-Pacific.</li>
            <li><strong>Top-Earning IPs:</strong> <em>Mobile Suit Gundam</em> (¥254.3B sales), <em>Dragon Ball</em> (~¥150B), and <em>One Piece</em> (~¥140B).</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("#### Revenue Breakdown by Business Unit")
    rev_df = pd.DataFrame({
        "Business Unit": ["Toys & Hobby", "Digital Games", "Visual & Music", "Amusement"],
        "Share (%)": [48, 33, 10, 9]
    })
    st.bar_chart(rev_df.set_index("Business Unit"), color="#FF0055", height=240)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 3: GLOBAL OPERATIONS
# ---------------------------------------------------------
st.markdown('<div id="operations"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">3. Bandai Namco’s Global Operations</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">A transnational production, development, and distribution network spanning four major regions</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")
with col1:
    st.markdown("""
    <div class="card">
        <h4>1. Japan (Domestic Core & R&D Hub)</h4>
        <ul>
            <li><strong>Headquarters:</strong> Minato-ku, Tokyo.</li>
            <li><strong>Manufacturing Hub:</strong> Shizuoka plant produces authentic plastic model kits using high-precision multi-color injection molding.</li>
            <li><strong>Key Market:</strong> Generates ~65–70% of group revenue via domestic retail, capsule machines, and amusement centers.</li>
        </ul>
    </div>
    <div class="card-orange">
        <h4>2. North America (Largest Overseas Market)</h4>
        <ul>
            <li><strong>Regional HQ:</strong> Irvine, California (Bandai Namco Holdings USA).</li>
            <li><strong>Operations:</strong> Major publishing, distribution, and localization hubs for console games (<em>Elden Ring</em>, <em>Tekken 8</em>) and merchandise.</li>
            <li><strong>Growth:</strong> Rising demand for anime collectibles, entertainment goods, and card games.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card-green">
        <h4>3. Europe (Publishing & Mobile Expansion)</h4>
        <ul>
            <li><strong>Major Operations:</strong> Lyon (France), UK, Germany, Italy, and Spain.</li>
            <li><strong>Development Hubs:</strong> Mobile development in Barcelona (Spain) and regional publishing arms in France and the UK.</li>
            <li><strong>Key Market:</strong> Europe accounts for over 40% of unit shipments for flagship console titles like <em>Elden Ring</em>.</li>
        </ul>
    </div>
    <div class="card">
        <h4>4. Asia-Pacific & China (Manufacturing & High Growth)</h4>
        <ul>
            <li><strong>China (Shanghai & Shenzhen):</strong> Retail and amusement expansion ("Bandai Namco Shanghai Cultural Center") plus OEM manufacturing supply chains in Guangdong.</li>
            <li><strong>Southeast Asia & India:</strong> Studio operations in Malaysia alongside expanding licensing and distribution across India, Thailand, and South Korea.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 4: CHILD COMPANIES & COMPETITION
# ---------------------------------------------------------
st.markdown('<div id="subsidiaries"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">4. Child Companies & Market Competition</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Subsidiaries, specialized divisions, and their direct global & regional rivals</div>', unsafe_allow_html=True)

st.info("💡 **Spotlight on Collectibles:** Within **Bandai Spirits**, **Tamashii Nations** (known for *S.H.Figuarts*, *Metal Build*, and *Soul of Chogokin*) faces strong competition from budget-friendly, high-detail Chinese manufacturers such as **Zhongdong Toys (ZD Toys)**, alongside rivals like Hot Toys and Good Smile Company.")

subsidiaries_data = [
    {
        "Child Company / Division": "Tamashii Nations (Bandai Spirits)",
        "Core Focus & Flagship Brands": "High-end collector action figures, die-cast mecha (S.H.Figuarts, Metal Build, Gundam Universe)",
        "Key Competitors": "Zhongdong Toys (ZD Toys), Hot Toys, Good Smile Company (Figma), Medicom (MAFEX), Hasbro (Marvel Legends)"
    },
    {
        "Child Company / Division": "Bandai Co., Ltd.",
        "Core Focus & Flagship Brands": "Mass-market toys, Gashapon (capsule toys), Tamagotchi, Super Sentai / Kamen Rider toys, trading cards",
        "Key Competitors": "LEGO Group, Mattel, Hasbro, Takara Tomy, Moose Toys"
    },
    {
        "Child Company / Division": "Bandai Spirits (Hobby Division)",
        "Core Focus & Flagship Brands": "Gunpla (Gundam plastic models), Banpresto prize figures, Ichibankuji character lotteries",
        "Key Competitors": "Kotobukiya, Good Smile Company, Tamiya, Sega Prize, Furyu"
    },
    {
        "Child Company / Division": "Bandai Namco Entertainment & Studios",
        "Core Focus & Flagship Brands": "Console, PC & mobile games (Tekken, Elden Ring, Dragon Ball: Sparking! Zero, Pac-Man)",
        "Key Competitors": "Capcom, Square Enix, Sega, Sony Interactive Entertainment, Nintendo, Electronic Arts"
    },
    {
        "Child Company / Division": "Bandai Namco Filmworks (Sunrise)",
        "Core Focus & Flagship Brands": "Anime production & IP creation (Mobile Suit Gundam, Love Live!, Code Geass, Cowboy Bebop)",
        "Key Competitors": "Toei Animation, MAPPA, Studio Pierrot, Aniplex (Sony), Kyoto Animation"
    },
    {
        "Child Company / Division": "Bandai Namco Music Live (Lantis)",
        "Core Focus & Flagship Brands": "Anime soundtracks, voice-actor idol management, live concerts & festivals",
        "Key Competitors": "Sony Music Japan (Sacra Music), Avex Pictures, Pony Canyon, Bushiroad Music"
    },
    {
        "Child Company / Division": "Bandai Namco Amusement / Experience",
        "Core Focus & Flagship Brands": "Arcade cabinets, VR zones, indoor theme parks (Namco, Bandai Namco Cross Stores)",
        "Key Competitors": "Sega Sammy (GiGO), Taito (Square Enix), Konami Amusement, Round One"
    },
    {
        "Child Company / Division": "MegaHouse & Sun-Star Stationery",
        "Core Focus & Flagship Brands": "Scale anime figures (Portrait.Of.Pirates), Rubik's Cube (Japan), character stationery",
        "Key Competitors": "Alter, Max Factory, Sanrio, Kokuyo, Pentel"
    }
]

df_subs = pd.DataFrame(subsidiaries_data)
st.dataframe(df_subs, use_container_width=True, hide_index=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 5: ECONOMIC IMPACTS
# ---------------------------------------------------------
st.markdown('<div id="economic"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">5. Economic Impacts</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">How Bandai Namco drives global entertainment economics—and the market pressures it creates</div>', unsafe_allow_html=True)

col_pos, col_neg = st.columns(2, gap="large")
with col_pos:
    st.markdown("### ✅ Positive Economic Impacts")
    st.markdown("""
    <div class="card-green">
        <h4>1. Global Job Creation</h4>
        <p>Employs over <strong>11,345 full-time staff</strong> and <strong>13,800+ temporary/retail workers</strong> globally across game engineering, animation, product design, and retail operations.</p>
    </div>
    <div class="card-green">
        <h4>2. Investment in Production Infrastructure</h4>
        <p>Multi-billion-yen investments in automated precision molding plants in Shizuoka, Japan, and overseas development studios in Malaysia, Spain, and North America.</p>
    </div>
    <div class="card-green">
        <h4>3. Boosting Partner Studios & Local Retail</h4>
        <p>Funds independent developers (e.g., FromSoftware for <em>Elden Ring</em>, CyberConnect2) and drives foot traffic to hobby shops, comic stores, and malls worldwide.</p>
    </div>
    """, unsafe_allow_html=True)

with col_neg:
    st.markdown("### ❌ Negative Economic Impacts")
    st.markdown("""
    <div class="card-red">
        <h4>1. Wage & Restructuring Concerns</h4>
        <p>In late 2024, Bandai Namco faced scrutiny in Japan for pressuring ~200 staff into voluntary resignation after cancelling live-service titles.</p>
    </div>
    <div class="card-red">
        <h4>2. IP Licensing Dominance</h4>
        <p>Exclusive master toy and game licenses for major franchises lock smaller toy makers and independent studios out of top-tier intellectual property.</p>
    </div>
    <div class="card-red">
        <h4>3. High Consumer Pricing & Scalping</h4>
        <p>Limited-edition <strong>Tamashii Nations</strong> and Premium Bandai drops create artificial scarcity, driving secondary market inflation and high import markups for overseas buyers.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 6: SOCIAL IMPACTS
# ---------------------------------------------------------
st.markdown('<div id="social"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">6. Social & Cultural Impacts</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Shaping global pop culture, fandom communities, and consumer habits</div>', unsafe_allow_html=True)

col_pos, col_neg = st.columns(2, gap="large")
with col_pos:
    st.markdown("### ✅ Positive Social Impacts")
    st.markdown("""
    <div class="card-green">
        <h4>1. Global Cultural Exchange</h4>
        <p>Exports Japanese storytelling, art, and gaming culture globally—connecting millions of fans through universal icons like <em>Pac-Man</em>, <em>Gundam</em>, and <em>Tamagotchi</em>.</p>
    </div>
    <div class="card-green">
        <h4>2. Community & Inclusive Employment</h4>
        <p>Operates <strong>Bandai Namco Will Inc.</strong>, a dedicated subsidiary promoting meaningful employment for people with disabilities, alongside global competitive gaming events.</p>
    </div>
    """, unsafe_allow_html=True)

with col_neg:
    st.markdown("### ❌ Negative Social Impacts")
    st.markdown("""
    <div class="card-red">
        <h4>1. Gacha Monetization & Spending Concerns</h4>
        <p>Heavy reliance on randomized "gacha" mechanics in mobile games and physical blind-box/lottery formats raises concerns over youth spending and addictive habits.</p>
    </div>
    <div class="card-red">
        <h4>2. Pressure on Independent Venues & Shops</h4>
        <p>Direct-to-consumer platforms and large corporate entertainment centers squeeze smaller independent local hobby and arcade operators.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 7: ENVIRONMENTAL IMPACTS
# ---------------------------------------------------------
st.markdown('<div id="environmental"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">7. Environmental Impacts & Circularity</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Managing petroleum-based plastics, supply chain emissions, and circular recycling</div>', unsafe_allow_html=True)

col_pos, col_neg = st.columns(2, gap="large")
with col_pos:
    st.markdown("### 🌱 Positive Environmental Efforts")
    st.markdown("""
    <div class="card-green">
        <h4>1. Net-Zero Carbon Targets by 2050</h4>
        <p>Committed to cutting Scope 1 & 2 CO₂ emissions by <strong>35% by 2030</strong> and achieving <strong>Net Zero by 2050</strong>, supported by renewable energy procurement and carbon offsets.</p>
    </div>
    <div class="card-green">
        <h4>2. Plastic Recycling & Bio-Materials</h4>
        <p>Collects leftover plastic runners from fans across Japan for chemical recycling into new kits, and tests alternative materials made from <strong>limestone (LIMEX) and eggshell plastics</strong>.</p>
    </div>
    """, unsafe_allow_html=True)

with col_neg:
    st.markdown("### ⚠️ Negative Environmental Impacts")
    st.markdown("""
    <div class="card-red">
        <h4>1. Heavy Dependence on Petroleum Plastics</h4>
        <p>Millions of model kits, <strong>Tamashii Nations</strong> action figures, and capsule toys rely heavily on ABS, PVC, and polystyrene plastics.</p>
    </div>
    <div class="card-red">
        <h4>2. Global Shipping & Packaging Footprint</h4>
        <p>Transnational air and sea freight of bulky collector boxes, plastic trays, and arcade hardware generates substantial Scope 3 emissions and packaging waste.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 8: TECHNOLOGICAL INNOVATIONS
# ---------------------------------------------------------
st.markdown('<div id="innovation"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">8. Technological Innovations</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Blending precision manufacturing, AI research, and interactive entertainment</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3, gap="medium")
with c1:
    st.markdown("""
    <div class="card">
        <h4>🏭 Multi-Color Injection Molding</h4>
        <p>Precision engineering at the <strong>Bandai Hobby Center</strong> molds multiple plastic colors and textures onto a single runner without glue or paint.</p>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="card-orange">
        <h4>🤖 AI & Game Engine R&D</h4>
        <p><strong>Bandai Namco Research</strong> develops AI workflows for character behavior, automated testing, and motion capture to speed up game development.</p>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="card-green">
        <h4>🌐 Phygital & Connected Toys</h4>
        <p>Links physical products with digital ecosystems—such as NFC-enabled devices, digital card battle apps, and connected fan communities.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 9: CHALLENGES, CRITICISMS & CONCLUSION
# ---------------------------------------------------------
st.markdown('<div id="challenges"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">9. Challenges, Criticisms & Conclusion</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Key strategic risks and final takeaways on Bandai Namco as a global TNC</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.1, 1], gap="large")
with col1:
    st.markdown("### Key Challenges & Criticisms")
    st.markdown("""
    <div class="card-red">
        <ul>
            <li><strong>1. Regulatory Scrutiny on Gacha & Loot Boxes:</strong> Tightening consumer protection rules across major regions targeting randomized in-game mechanics.</li>
            <li><strong>2. Rising Overseas Toy Competitors:</strong> Agile, lower-cost manufacturers expand across Asia and global e-commerce, pressuring traditional pricing and market share.</li>
            <li><strong>3. Live-Service Game Volatility & Labor:</strong> High development costs and sudden cancellations of online titles creating financial and workforce friction.</li>
            <li><strong>4. Plastic Sustainability Transition:</strong> Balancing collector expectations for durable materials with stricter global plastic rules.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### Conclusion")
    st.markdown("""
    <div class="card">
        <h4>Summary: Scaling Global IP</h4>
        <p>Bandai Namco shows how a modern transnational corporation scales intellectual property across borders by uniting physical manufacturing with digital games, anime, and amusement.</p>
        <p>Sustaining long-term growth requires balancing global expansion against <strong>plastic waste, monetization ethics, workforce well-being, and intensifying international competition</strong>.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# SECTION 10: END QUIZ (10 QUESTIONS)
# ---------------------------------------------------------
st.markdown('<div id="quiz"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">10. End-of-Presentation Quiz</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Answer all 10 questions below and submit to check your score in the Summary section</div>', unsafe_allow_html=True)

q_col1, q_col2 = st.columns(2, gap="large")
for idx, item in enumerate(QUIZ_QUESTIONS):
    target_col = q_col1 if idx < 5 else q_col2
    with target_col:
        st.markdown(f'<div class="quiz-box"><strong>{item["q"]}</strong></div>', unsafe_allow_html=True)
        choice = st.radio(
            f"Select an answer for Question {idx + 1}:",
            item["options"],
            index=None,
            key=f"q_radio_{idx}",
            label_visibility="collapsed"
        )
        if choice is not None:
            st.session_state.quiz_answers[idx] = choice

        if st.session_state.quiz_submitted:
            if choice == item["answer"]:
                st.success(f"Correct! ({item['answer']})")
            elif choice is None:
                st.warning(f"Unanswered — Correct answer: {item['answer']}")
            else:
                st.error(f"Incorrect — Correct answer: {item['answer']}")

st.markdown("")
c_sub, c_rst = st.columns(2, gap="medium")
with c_sub:
    if st.button("✅ Submit Quiz", type="primary", use_container_width=True, key="submit_quiz_top"):
        st.session_state.quiz_submitted = True
        st.rerun()
with c_rst:
    st.button("🔄 Reset Quiz Answers", use_container_width=True, on_click=reset_quiz, key="reset_quiz_top")

st.markdown("---")

# ---------------------------------------------------------
# SECTION 11: PRESENTATION & QUIZ SUMMARY
# ---------------------------------------------------------
st.markdown('<div id="summary"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">11. Presentation & Quiz Summary</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Key takeaways from the presentation alongside your 10-question quiz results</div>', unsafe_allow_html=True)

correct_count = sum(
    1 for idx, item in enumerate(QUIZ_QUESTIONS)
    if st.session_state.quiz_answers.get(idx) == item["answer"]
)
total_q = len(QUIZ_QUESTIONS)
pct = int((correct_count / total_q) * 100)

s1, s2, s3 = st.columns(3, gap="medium")
with s1:
    st.metric("Quiz Score", f"{correct_count} / {total_q}", f"{pct}% Accuracy")
with s2:
    st.metric("Revenue Scale", "¥1.35 Trillion", "~$8.59B USD (FY26)")
with s3:
    st.metric("2050 Climate Goal", "Net Zero", "35% Cut by 2030")

st.markdown("")
col_key, col_rev = st.columns([1.05, 1.15], gap="large")

with col_key:
    st.markdown("### Core Takeaways")
    st.markdown("""
    <div class="card">
        <ul>
            <li><strong>IP Axis Strategy:</strong> Unites toys & hobby (~48%), digital games (~33%), visual & music (~10%), and amusement (~9%) under shared franchises.</li>
            <li><strong>Global Footprint:</strong> Anchored in Tokyo and Shizuoka with major hubs in North America, Europe, and Asia-Pacific.</li>
            <li><strong>Competitive Landscape:</strong> Subsidiaries span collectors (including Tamashii Nations vs. Zhongdong Toys), games, anime, music, and arcades.</li>
            <li><strong>Balanced Growth:</strong> Weighs innovation and circular recycling against gacha regulation, plastic use, and workforce pressures.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_rev:
    st.markdown("### Quiz Breakdown")
    review_rows = []
    for idx, item in enumerate(QUIZ_QUESTIONS):
        user_ans = st.session_state.quiz_answers.get(idx, "Not answered")
        is_right = (user_ans == item["answer"])
        review_rows.append({
            "Q#": idx + 1,
            "Topic": item["topic"],
            "Your Answer": user_ans,
            "Correct Answer": item["answer"],
            "Status": "✅ Pass" if is_right else "❌ Review"
        })
    st.dataframe(pd.DataFrame(review_rows), use_container_width=True, hide_index=True)
    st.button("🔄 Reset Quiz Answer Sheet", use_container_width=True, on_click=reset_quiz, key="reset_quiz_bottom")
