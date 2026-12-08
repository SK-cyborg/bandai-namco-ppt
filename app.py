import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Bandai Namco Holdings",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Presentation Styling (Dark/Vibrant Bandai Namco Theme)
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .slide-header {
        font-size: 2.6rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #FF0055, #FF7700, #FFCC00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .slide-sub {
        font-size: 1.2rem;
        color: #a0aab5;
        margin-bottom: 1.5rem;
        border-bottom: 1px solid #2b313e;
        padding-bottom: 0.8rem;
    }
    .card {
        background-color: #161b22;
        border-left: 5px solid #FF0055;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
    .card-orange {
        background-color: #161b22;
        border-left: 5px solid #FF7700;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    .card-green {
        background-color: #161b22;
        border-left: 5px solid #00CC88;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    .card-red {
        background-color: #161b22;
        border-left: 5px solid #FF4B4B;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Slide Definitions
SLIDES = [
    "1. Bandai Namco Overview",
    "2. Background & Key Metrics",
    "3. Global Operations",
    "4. Child Companies & Competition",
    "5. Economic Impacts",
    "6. Social Impacts",
    "7. Environmental Impacts",
    "8. Technological Innovations",
    "9. Challenges & Conclusion"
]

# Session State for Navigation
if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

def next_slide():
    if st.session_state.slide_idx < len(SLIDES) - 1:
        st.session_state.slide_idx += 1

def prev_slide():
    if st.session_state.slide_idx > 0:
        st.session_state.slide_idx -= 1

# Sidebar Navigation
with st.sidebar:
    st.title("🎮 Bandai Namco")
    st.caption("Global Entertainment & IP Transnational Corporation")
    st.markdown("---")
    selected_slide = st.radio(
        "Navigate Slides:",
        SLIDES,
        index=st.session_state.slide_idx
    )
    st.session_state.slide_idx = SLIDES.index(selected_slide)
    
    st.markdown("---")
    col_prev, col_next = st.columns(2)
    with col_prev:
        st.button("⬅️ Previous", on_click=prev_slide, use_container_width=True)
    with col_next:
        st.button("Next ➡️", on_click=next_slide, use_container_width=True)
    
    st.progress((st.session_state.slide_idx + 1) / len(SLIDES))
    st.caption(f"Slide {st.session_state.slide_idx + 1} of {len(SLIDES)}")

current_idx = st.session_state.slide_idx

# ---------------------------------------------------------
# SLIDE 1: OVERVIEW
# ---------------------------------------------------------
if current_idx == 0:
    st.markdown('<div class="slide-header">Bandai Namco Holdings Inc.</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">A Global Entertainment & Intellectual Property Transnational Corporation</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1.4, 1])
    with col1:
        st.markdown("""
        <div class="card">
            <h3>Global Entertainment Powerhouse</h3>
            <p><strong>Bandai Namco Holdings Inc.</strong> is one of the world's largest entertainment transnational corporations (TNCs). Operating across Asia, North America, and Europe, it leads global pop culture through its <strong>"IP Axis Strategy"</strong>—leveraging franchises (such as <em>Gundam</em>, <em>Dragon Ball</em>, <em>Pac-Man</em>, and <em>Elden Ring</em>) simultaneously across toys, video games, anime, music, and amusement arcades.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### Core Pillars of the IP Axis Strategy")
        c1, c2, c3, c4 = st.columns(4)
        c1.info("🧸 **Toys & Hobby**\n\nGunpla, Tamashii Nations, Gashapon")
        c2.warning("🎮 **Digital Games**\n\nConsole, PC & Mobile Blockbusters")
        c3.success("🎬 **Visual & Music**\n\nAnime Studios & Live Events")
        c4.error("🕹️ **Amusement**\n\nArcades & Cross Stores")

    with col2:
        st.markdown("""
        <div class="card-orange">
            <h4>Presentation Roadmap</h4>
            <ul>
                <li><strong>Background & Scale:</strong> Corporate origins, HQ, and financial performance.</li>
                <li><strong>Global Operations:</strong> Regional hubs across Japan, North America, Europe & Asia.</li>
                <li><strong>Child Companies & Rivals:</strong> Subsidiary breakdown including Tamashii Nations vs. Zhongdong Toys.</li>
                <li><strong>Global Footprint:</strong> Economic, Social, and Environmental impacts.</li>
                <li><strong>Innovation & Outlook:</strong> R&D breakthroughs, industry challenges, and conclusion.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SLIDE 2: BACKGROUND & KEY METRICS
# ---------------------------------------------------------
elif current_idx == 1:
    st.markdown('<div class="slide-header">Background Information & Scale</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">Corporate profile, financial performance, and core business units</div>', unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Founded (Merger)", "Sept 29, 2005", "Bandai (1950) + Namco (1955)")
    m2.metric("Headquarters", "Minato, Tokyo", "Japan")
    m3.metric("Consolidated Revenue", "¥1.35 Trillion", "~$8.59 Billion USD (FY2026)")
    m4.metric("Global Workforce", "11,345+ Core", "+13,800 Temporary/Retail Staff")

    st.markdown("---")
    col1, col2 = st.columns(2)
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
            "Business Unit": ["Toys & Hobby", "Digital (Video Games)", "Visual & Music (Anime)", "Amusement Facilities"],
            "Share (%)": [48, 33, 10, 9]
        })
        st.bar_chart(rev_df.set_index("Business Unit"), color="#FF0055")

# ---------------------------------------------------------
# SLIDE 3: GLOBAL OPERATIONS
# ---------------------------------------------------------
elif current_idx == 2:
    st.markdown('<div class="slide-header">Bandai Namco’s Global Operations</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">A transnational production, development, and distribution network spanning four major regions</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="card">
            <h4>1. Japan (Domestic Core & R&D Hub)</h4>
            <ul>
                <li><strong>Headquarters:</strong> Minato-ku, Tokyo.</li>
                <li><strong>Manufacturing Hub:</strong> Bandai Hobby Center in Shizuoka produces 100% of authentic Gunpla plastic model kits using high-precision multi-color injection molding.</li>
                <li><strong>Key Market:</strong> Generates ~65–70% of group revenue via domestic retail, Gashapon machines, and amusement centers.</li>
            </ul>
        </div>
        <div class="card-orange">
            <h4>2. North America (Largest Overseas Market)</h4>
            <ul>
                <li><strong>Regional HQ:</strong> Irvine, California (Bandai Namco Holdings USA).</li>
                <li><strong>Operations:</strong> Major publishing, distribution, and localization hubs for console games (<em>Elden Ring</em>, <em>Tekken 8</em>) and collector toys.</li>
                <li><strong>Growth:</strong> Surging demand for anime merchandise, Shonen Jump collectibles, and card games.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card-green">
            <h4>3. Europe (Publishing & Mobile Expansion)</h4>
            <ul>
                <li><strong>Major Operations:</strong> Lyon (France), UK, Germany, Italy, and Spain.</li>
                <li><strong>Development Hubs:</strong> Bandai Namco Mobile in Barcelona (Spain) and publishing arms in France/UK.</li>
                <li><strong>Key Market:</strong> Europe accounts for over 40% of unit shipments for flagship console titles like <em>Elden Ring</em>.</li>
            </ul>
        </div>
        <div class="card">
            <h4>4. Asia-Pacific & China (Manufacturing & High Growth)</h4>
            <ul>
                <li><strong>China (Shanghai & Shenzhen):</strong> Massive retail and amusement expansion ("Bandai Namco Shanghai Cultural Center") plus OEM manufacturing supply chains in Guangdong.</li>
                <li><strong>Southeast Asia & India:</strong> Bandai Namco Studios Malaysia (art/game dev hub) and expanding licensing/distribution in India, Thailand, and South Korea.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SLIDE 4: CHILD COMPANIES & COMPETITION
# ---------------------------------------------------------
elif current_idx == 3:
    st.markdown('<div class="slide-header">Child Companies & Market Competition</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">Subsidiaries, specialized divisions, and their direct global & regional rivals</div>', unsafe_allow_html=True)

    st.info("💡 **Spotlight on Collectibles:** Within **Bandai Spirits**, the premier collector division **Tamashii Nations** (known for *S.H.Figuarts*, *Metal Build*, and *Soul of Chogokin*) faces intense competition from budget-friendly, high-detail Chinese manufacturers such as **Zhongdong Toys (ZD Toys)**, alongside established rivals like Hot Toys and Good Smile Company.")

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

# ---------------------------------------------------------
# SLIDE 5: ECONOMIC IMPACTS
# ---------------------------------------------------------
elif current_idx == 4:
    st.markdown('<div class="slide-header">Economic Impacts</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">How Bandai Namco drives global entertainment economics—and the market pressures it creates</div>', unsafe_allow_html=True)

    col_pos, col_neg = st.columns(2)
    with col_pos:
        st.markdown("### ✅ Positive Economic Impacts")
        st.markdown("""
        <div class="card-green">
            <h4>1. Global Job Creation</h4>
            <p>Employs over <strong>11,345 full-time staff</strong> and <strong>13,800+ temporary/retail workers</strong> globally across game engineering, animation, toy sculpting, and retail operations.</p>
        </div>
        <div class="card-green">
            <h4>2. Investment in Production Infrastructure</h4>
            <p>Multi-billion-yen investments in automated precision molding plants in Shizuoka, Japan, and overseas development studios in Malaysia, Spain, and North America.</p>
        </div>
        <div class="card-green">
            <h4>3. Boosting Partner Studios & Local Retail</h4>
            <p>Funds independent developers (e.g., FromSoftware for <em>Elden Ring</em>, CyberConnect2) and drives foot traffic to hobby shops, comic stores, and malls worldwide via Cross Stores and Gashapon hubs.</p>
        </div>
        """, unsafe_allow_html=True)

    with col_neg:
        st.markdown("### ❌ Negative Economic Impacts")
        st.markdown("""
        <div class="card-red">
            <h4>1. Wage & Restructuring Concerns</h4>
            <p>In late 2024, Bandai Namco faced scrutiny in Japan for pressuring ~200 staff into voluntary resignation ("oidashi beya" rooms) after cancelling live-service titles.</p>
        </div>
        <div class="card-red">
            <h4>2. IP Licensing Dominance</h4>
            <p>Exclusive master toy and game licenses for major Shonen Jump franchises (<em>Dragon Ball</em>, <em>One Piece</em>, <em>Naruto</em>) lock smaller toy makers and indie studios out of top-tier anime IPs.</p>
        </div>
        <div class="card-red">
            <h4>3. High Consumer Pricing & Scalping</h4>
            <p>Limited-edition Tamashii Nations / P-Bandai drops create artificial scarcity, driving secondary market inflation and high import markups for overseas fans.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SLIDE 6: SOCIAL IMPACTS
# ---------------------------------------------------------
elif current_idx == 5:
    st.markdown('<div class="slide-header">Social & Cultural Impacts</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">Shaping global pop culture, fandom communities, and consumer habits</div>', unsafe_allow_html=True)

    col_pos, col_neg = st.columns(2)
    with col_pos:
        st.markdown("### ✅ Positive Social Impacts")
        st.markdown("""
        <div class="card-green">
            <h4>1. Global Cultural Exchange ("Cool Japan")</h4>
            <p>Exports Japanese storytelling, art, and gaming culture globally—connecting millions of fans through universal icons like <em>Pac-Man</em>, <em>Gundam</em>, and <em>Tamagotchi</em>.</p>
        </div>
        <div class="card-green">
            <h4>2. Community & Inclusive Employment</h4>
            <p>Operates <strong>Bandai Namco Will Inc.</strong>, a dedicated subsidiary promoting meaningful employment for people with disabilities, alongside community gaming tournaments (Tekken World Tour).</p>
        </div>
        """, unsafe_allow_html=True)

    with col_neg:
        st.markdown("### ❌ Negative Social Impacts")
        st.markdown("""
        <div class="card-red">
            <h4>1. Gacha Monetization & Gambling Concerns</h4>
            <p>Heavy reliance on randomized "gacha" mechanics in mobile games (<em>Dragon Ball Z Dokkan Battle</em>) and physical blind-box/Ichibankuji lotteries raises concerns over youth spending and addictive behavior.</p>
        </div>
        <div class="card-red">
            <h4>2. Decline of Independent Arcades & Hobby Shops</h4>
            <p>Direct-to-consumer platforms (Premium Bandai) and large corporate Bandai Namco Cross Stores squeeze smaller independent local hobby and arcade operators.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SLIDE 7: ENVIRONMENTAL IMPACTS
# ---------------------------------------------------------
elif current_idx == 6:
    st.markdown('<div class="slide-header">Environmental Impacts & Circularity</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">Managing petroleum-based plastics, supply chain emissions, and circular recycling</div>', unsafe_allow_html=True)

    col_pos, col_neg = st.columns(2)
    with col_pos:
        st.markdown("### 🌱 Positive Environmental Efforts")
        st.markdown("""
        <div class="card-green">
            <h4>1. Net-Zero Carbon Targets by 2050</h4>
            <p>Committed to cutting Scope 1 & 2 CO₂ emissions by <strong>35% by 2030</strong> and achieving <strong>Net Zero by 2050</strong>. Shizuoka's Bandai Hobby Center utilizes renewable PPAs and carbon offsetting.</p>
        </div>
        <div class="card-green">
            <h4>2. Gunpla Recycle Project & Bio-Materials</h4>
            <p>Collects leftover plastic runners from fans across Japan for chemical recycling into new kits, and pioneers alternative materials made from <strong>limestone (LIMEX) and eggshell plastics</strong>.</p>
        </div>
        """, unsafe_allow_html=True)

    with col_neg:
        st.markdown("### ⚠️ Negative Environmental Impacts")
        st.markdown("""
        <div class="card-red">
            <h4>1. Heavy Dependence on Petroleum Plastics</h4>
            <p>Millions of Gunpla model kits, Tamashii Nations action figures, and Gashapon capsules rely heavily on ABS, PVC, and polystyrene plastics.</p>
        </div>
        <div class="card-red">
            <h4>2. Global Shipping & Packaging Footprint</h4>
            <p>Transnational air and sea freight of bulky collector boxes, plastic blister trays, and arcade hardware generates substantial Scope 3 emissions and packaging waste.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SLIDE 8: TECHNOLOGICAL INNOVATIONS
# ---------------------------------------------------------
elif current_idx == 7:
    st.markdown('<div class="slide-header">Technological Innovations</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">Blending precision manufacturing, AI research, and interactive entertainment</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="card">
            <h4>🏭 Multi-Color Injection Molding</h4>
            <p>Proprietary precision engineering at the <strong>Bandai Hobby Center</strong> allows up to four different plastic colors and textures to be molded onto a single Gunpla runner without glue or paint.</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="card-orange">
            <h4>🤖 AI & Game Engine R&D</h4>
            <p><strong>Bandai Namco Research</strong> develops generative AI workflows for NPC behavior, automated QA testing, and motion capture to accelerate AAA console development.</p>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="card-green">
            <h4>🌐 Metaverse & Phygital Toys</h4>
            <p>Integrating physical toys with digital ecosystems—such as NFC-enabled Tamagotchi devices, digital card battle apps, and virtual Gundam fan communities.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------
# SLIDE 9: CHALLENGES, CRITICISMS & CONCLUSION
# ---------------------------------------------------------
elif current_idx == 8:
    st.markdown('<div class="slide-header">Challenges, Criticisms & Conclusion</div>', unsafe_allow_html=True)
    st.markdown('<div class="slide-sub">Key strategic risks and final takeaways on Bandai Namco as a global TNC</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1.1, 1])
    with col1:
        st.markdown("### Key Challenges & Criticisms")
        st.markdown("""
        <div class="card-red">
            <ul>
                <li><strong>1. Regulatory Scrutiny on Loot Boxes / Gacha:</strong> Tightening consumer protection laws in the EU, China, and US targeting randomized in-game purchases.</li>
                <li><strong>2. Rising Competition from Chinese Toy Makers:</strong> Agile, lower-cost rivals like <strong>Zhongdong Toys (ZD Toys)</strong>, Blokees, and Pop Mart challenge Tamashii Nations and Bandai in Asia and global e-commerce.</li>
                <li><strong>3. Live-Service Game Volatility & Labor:</strong> High development costs and sudden cancellations of online games (e.g., <em>Blue Protocol</em>) leading to workforce friction.</li>
                <li><strong>4. Plastic Sustainability Transition:</strong> Balancing collector expectations for durable ABS/PVC figures with stricter global plastic regulations.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("### Conclusion")
        st.markdown("""
        <div class="card">
            <h4>Summary: The Power & Paradox of an IP TNC</h4>
            <p>Bandai Namco exemplifies how a modern transnational corporation leverages cultural Intellectual Property across borders. By uniting physical toy engineering with digital gaming and anime production, it has achieved record global revenues (¥1.35T).</p>
            <p>However, Bandai Namco must continuously balance rapid global expansion against <strong>plastic waste, gacha ethics, workforce well-being, and rising international competitors</strong>.</p>
        </div>
        """, unsafe_allow_html=True)
        st.balloons()
