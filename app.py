"""
PhoneFix AI - Modern Device Repair & Silicon Diagnostics Workbench
Completely unique Apple Genius Bar & iFixit Pro Technician interface.
"""

import os
import sys

import streamlit as st

# Ensure project root is in python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from explanation_engine import ExplanationEngine
from inference_engine import DiagnosticResult, InferenceEngine
from nlp_processor import NLPProcessor
from utils.helpers import (
    get_difficulty_badge,
    get_severity_badge,
    load_assertions,
    load_countermeasures,
    load_rules,
    load_symptoms,
)

# =============================================================================
# WORKSTATION CONFIGURATION
# =============================================================================
st.set_page_config(
    page_title="PhoneFix Pro | Silicon Repair Workbench",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =============================================================================
# ULTRA-UNIQUE SILICON WORKBENCH CSS (iFixit & Apple Genius Bar Aesthetic)
# =============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .stApp {
        background: radial-gradient(circle at 50% 0%, #171126 0%, #0D0A14 60%, #07050A 100%);
        color: #F8FAFC;
    }

    header[data-testid="stHeader"] {
        background-color: transparent;
    }

    /* Top Genius Bar Service Toolbar */
    .genius-bar {
        background: rgba(26, 20, 42, 0.7);
        backdrop-filter: blur(16px);
        border: 1px solid rgba(168, 85, 247, 0.25);
        border-radius: 18px;
        padding: 16px 24px;
        margin-bottom: 22px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.1);
    }

    .brand-cluster {
        display: flex;
        align-items: center;
        gap: 16px;
    }

    .brand-avatar {
        background: linear-gradient(135deg, #A855F7 0%, #6366F1 100%);
        width: 48px;
        height: 48px;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        box-shadow: 0 0 25px rgba(168, 85, 247, 0.5);
    }

    .brand-title-main {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.55rem;
        font-weight: 700;
        letter-spacing: -0.5px;
        color: #FFFFFF;
        line-height: 1.1;
    }

    .brand-tagline {
        font-size: 0.78rem;
        color: #C084FC;
        font-weight: 600;
        letter-spacing: 0.5px;
    }

    /* Silicon Status Chips */
    .status-cluster {
        display: flex;
        gap: 10px;
    }

    .bench-chip {
        background: rgba(36, 27, 59, 0.8);
        border: 1px solid rgba(168, 85, 247, 0.2);
        border-radius: 10px;
        padding: 6px 14px;
        text-align: center;
    }

    .bench-val {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.1rem;
        font-weight: 700;
        color: #E9D5FF;
    }

    .bench-lbl {
        font-size: 0.62rem;
        text-transform: uppercase;
        color: #A855F7;
        font-weight: 700;
        letter-spacing: 0.8px;
    }

    /* Left Panel: Hardware Inspection Card */
    .device-chassis-card {
        background: rgba(22, 17, 36, 0.85);
        border: 1px solid rgba(168, 85, 247, 0.2);
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 20px;
    }

    .spec-row {
        display: flex;
        justify-content: space-between;
        padding: 8px 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        font-size: 0.85rem;
    }

    .spec-key {
        color: #94A3B8;
    }

    .spec-val {
        font-weight: 700;
        color: #F8FAFC;
        font-family: 'JetBrains Mono', monospace;
    }

    /* Component Quick-Select Pills */
    .comp-pill {
        display: inline-block;
        background: rgba(36, 27, 59, 0.6);
        border: 1px solid rgba(168, 85, 247, 0.3);
        border-radius: 20px;
        padding: 5px 12px;
        font-size: 0.78rem;
        color: #E2E8F0;
        margin-right: 6px;
        margin-bottom: 8px;
    }

    /* iFixit Style Repair Work Ticket */
    .repair-ticket {
        background: linear-gradient(180deg, rgba(28, 21, 46, 0.9) 0%, rgba(18, 14, 30, 0.95) 100%);
        border: 1px solid rgba(168, 85, 247, 0.3);
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 18px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
        position: relative;
        overflow: hidden;
    }

    .repair-ticket::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 6px;
        height: 100%;
        background: linear-gradient(180deg, #A855F7 0%, #06B6D4 100%);
    }

    .ticket-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        flex-wrap: wrap;
        gap: 10px;
    }

    .ticket-id {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        color: #C084FC;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 700;
    }

    .ticket-title {
        font-size: 1.35rem;
        font-weight: 800;
        color: #FFFFFF;
        margin: 2px 0 0 0;
    }

    .ticket-meta-row {
        display: flex;
        gap: 12px;
        margin-top: 14px;
        flex-wrap: wrap;
    }

    .ticket-chip {
        background: rgba(15, 12, 24, 0.8);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 8px;
        padding: 6px 12px;
        font-size: 0.82rem;
        color: #CBD5E1;
    }

    .tier-badge {
        font-family: 'JetBrains Mono', monospace;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 700;
    }

    .tier-l1 { background: rgba(16, 185, 129, 0.15); color: #34D399; border: 1px solid rgba(16, 185, 129, 0.3); }
    .tier-l2 { background: rgba(245, 158, 11, 0.15); color: #FBBF24; border: 1px solid rgba(245, 158, 11, 0.3); }
    .tier-l3 { background: rgba(239, 68, 68, 0.15); color: #F87171; border: 1px solid rgba(239, 68, 68, 0.3); }

    /* Segmented Navigation Bar */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(22, 17, 36, 0.8);
        padding: 8px;
        border-radius: 14px;
        border: 1px solid rgba(168, 85, 247, 0.2);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 700;
        font-size: 0.9rem;
        color: #94A3B8;
        background: transparent;
        border: none;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #7C3AED 0%, #A855F7 100%) !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.5);
    }

    /* Primary Action Button */
    button[kind="primary"] {
        background: linear-gradient(135deg, #9333EA 0%, #6366F1 100%) !important;
        border: none !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 20px rgba(147, 51, 234, 0.4) !important;
    }

    button[kind="primary"]:hover {
        background: linear-gradient(135deg, #A855F7 0%, #7C3AED 100%) !important;
        box-shadow: 0 6px 25px rgba(168, 85, 247, 0.6) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =============================================================================
# BACKEND INGESTION & CACHING
# =============================================================================
@st.cache_resource
def get_engine():
    nlp = NLPProcessor()
    engine = InferenceEngine()
    explainer = ExplanationEngine(engine)
    rules = load_rules()
    assertions = load_assertions()
    symptoms = load_symptoms()
    countermeasures = load_countermeasures()
    return nlp, engine, explainer, rules, assertions, symptoms, countermeasures


nlp_processor, inference_engine, explanation_engine, kb_rules, kb_assertions, kb_symptoms, kb_countermeasures = (
    get_engine()
)

if "active_symptoms" not in st.session_state:
    st.session_state.active_symptoms = set()
if "last_query" not in st.session_state:
    st.session_state.last_query = ""


# =============================================================================
# REPAIR TIER CALCULATOR
# =============================================================================
def get_tier_info(fault_name: str):
    f_low = fault_name.lower()
    if any(k in f_low for k in ["lint", "cache", "setting", "stuck button", "adware", "safe mode", "app", "dust", "cleaning"]):
        return "LEVEL 1", "tier-l1", "Quick DIY / Software Fix", "15 mins", "Plastic Probe / Software Tools"
    elif any(k in f_low for k in ["battery", "screen", "charging port", "camera", "speaker", "fan", "paste", "earpiece"]):
        return "LEVEL 2", "tier-l2", "Modular Teardown & Part Replacement", "45 mins", "iFixit Precision Toolkit & Heat Pad"
    else:
        return "LEVEL 3", "tier-l3", "Micro-Soldering / Logic Board BGA", "2 - 3 hours", "Microscope, Hot Air Rework, Multimeter"


# =============================================================================
# TOP SERVICE TOOLBAR
# =============================================================================
st.markdown(
    """
    <div class="genius-bar">
        <div class="brand-cluster">
            <div class="brand-avatar">🛠️</div>
            <div>
                <div class="brand-title-main">PhoneFix Pro Workbench</div>
                <div class="brand-tagline">Silicon Valley Electronics Diagnostic Station & Component Logic Engine</div>
            </div>
        </div>
        <div class="status-cluster">
            <div class="bench-chip">
                <div class="bench-val">100</div>
                <div class="bench-lbl">Logic Rules</div>
            </div>
            <div class="bench-chip">
                <div class="bench-val">300</div>
                <div class="bench-lbl">Assertions</div>
            </div>
            <div class="bench-chip">
                <div class="bench-val">50</div>
                <div class="bench-lbl">Probes</div>
            </div>
            <div class="bench-chip">
                <div class="bench-val" style="color: #34D399;">ONLINE</div>
                <div class="bench-lbl">Bench Telemetry</div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# =============================================================================
# NAVIGATION SEGMENTS
# =============================================================================
tab_bench, tab_prover, tab_docs, tab_cases = st.tabs(
    [
        "⚡ ACTIVE REPAIR BENCH",
        "🎯 ROOT-CAUSE PROVER",
        "📚 HARDWARE SCHEMATICS & RULES",
        "🧪 1-CLICK BENCHMARK INCIDENTS",
    ]
)


# =============================================================================
# TAB 1: ACTIVE REPAIR BENCH (FORWARD CHAINING)
# =============================================================================
with tab_bench:
    # 2-Column Split: Device Spec Telemetry (Left 35%) & Live Diagnostic Triage (Right 65%)
    col_bench_specs, col_bench_triage = st.columns([3.5, 6.5])

    with col_bench_specs:
        st.markdown(
            """
            <div class="device-chassis-card">
                <h4 style="margin: 0 0 12px 0; color: #E9D5FF; font-family: 'Space Grotesk', sans-serif;">📱 Target Device Architecture</h4>
            """,
            unsafe_allow_html=True,
        )

        # 2-Tier Selection: Form Factor Category & Specific Platform Model
        col_dev_cat, col_dev_gen = st.columns([1, 1])
        with col_dev_cat:
            dev_category = st.selectbox(
                "Device Category:",
                [
                    "Apple iPhone / iOS",
                    "Android Smartphone",
                    "Apple iPad / Tablet",
                    "Windows PC / Laptop",
                    "Apple MacBook / macOS",
                    "Custom / Other Electronics",
                ],
                index=0,
            )

        platform_models = {
            "Apple iPhone / iOS": [
                "Apple iPhone 15 Pro (A17 Pro)",
                "Apple iPhone 14 / 13 (A15 Bionic)",
                "Apple iPhone 12 / 11 (A14 / A13 Bionic)",
                "Legacy iPhone (Home Button / Touch ID)",
            ],
            "Android Smartphone": [
                "Samsung Galaxy S24 Ultra (Snapdragon 8 Gen 3)",
                "Google Pixel 8 Pro (Tensor G3)",
                "OnePlus 12 / Flagship (Snapdragon 8)",
                "Xiaomi / Mid-Range Android (Dimensity / Snapdragon)",
            ],
            "Apple iPad / Tablet": [
                "Apple iPad Pro 12.9 (M2 Silicon)",
                "Apple iPad Air / Mini (M1 / A15)",
                "Samsung Galaxy Tab S9 (Snapdragon)",
            ],
            "Windows PC / Laptop": [
                "Windows 11 Ultrabook (Intel Core Ultra)",
                "Gaming Laptop (Core i9 / Ryzen 9 + RTX GPU)",
                "Business Laptop (Lenovo ThinkPad / Dell XPS)",
                "Desktop Workstation / Custom Rig",
            ],
            "Apple MacBook / macOS": [
                "Apple MacBook Pro 16 (M3 Max Silicon)",
                "Apple MacBook Air 13 / 15 (M2 / M3)",
                "Legacy Intel MacBook Pro (Core i7 / T2 Chip)",
            ],
            "Custom / Other Electronics": [
                "Custom IoT Device / Embedded Board (ARM Cortex / ESP32)",
                "Handheld Console (Steam Deck / Nintendo Switch)",
                "Other Generic Electronics Workbench Target",
            ],
        }

        with col_dev_gen:
            dev_type = st.selectbox(
                "Model / Architecture:",
                platform_models.get(dev_category, ["Generic Device"]),
                index=0,
            )

        battery_state = st.select_slider(
            "Battery Cell Health Index:",
            options=["> 90% (Peak Capacity)", "80% - 90% (Normal)", "70% - 80% (Degraded)", "< 70% (Service Recommended)"],
            value="80% - 90% (Normal)",
        )

        dev_specs_db = {
            "Apple iPhone 15 Pro (A17 Pro)": {
                "chassis": "Titanium Unibody (IP68 Glued)",
                "logic": "Stacked Dual-Layer Sandwich BGA",
                "battery": "Li-Ion Pouch (4.45V High-Voltage)",
                "diag": "USB-PD / UART / Apple DFU",
            },
            "Apple iPhone 14 / 13 (A15 Bionic)": {
                "chassis": "Ceramic Shield / Aluminum (IP68)",
                "logic": "Stacked Logic Board with Lightning Port",
                "battery": "L-Shaped Li-Ion Pouch (4.45V)",
                "diag": "Lightning / Apple Diagnostics",
            },
            "Apple iPhone 12 / 11 (A14 / A13 Bionic)": {
                "chassis": "Glass Back / Aerospace Aluminum",
                "logic": "A-Series SoC / Face ID Flood Illuminator",
                "battery": "Single-Cell Li-Ion (3.83V)",
                "diag": "Lightning Bus / Recovery Mode",
            },
            "Legacy iPhone (Home Button / Touch ID)": {
                "chassis": "Unibody Aluminum Housing",
                "logic": "Single-Layer Logic Board / Touch ID Home Dome",
                "battery": "Rectangular Li-Ion Cell (3.82V)",
                "diag": "USB-Lightning Serial",
            },
            "Samsung Galaxy S24 Ultra (Snapdragon 8 Gen 3)": {
                "chassis": "Armor Aluminum / Gorilla Armor (IP68)",
                "logic": "Single PCB with Vapor Chamber",
                "battery": "Li-Po Fast-Charging Pouch (4.4V)",
                "diag": "USB 3.2 Gen 2 / Samsung Odin Mode",
            },
            "Google Pixel 8 Pro (Tensor G3)": {
                "chassis": "Polished Aluminum / Gorilla Glass Victus",
                "logic": "Integrated Google Titan M2 Security Hub",
                "battery": "Li-Ion High-Capacity Cell (4.42V)",
                "diag": "USB-C / Android Fastboot Mode",
            },
            "OnePlus 12 / Flagship (Snapdragon 8)": {
                "chassis": "Curved Glass Unibody (IP65/IP68)",
                "logic": "Dual-Cell Fast Charge Sub-Board",
                "battery": "Dual-Cell Li-Po (100W SuperVOOC)",
                "diag": "Qualcomm EDL / USB-C Fastboot",
            },
            "Xiaomi / Mid-Range Android (Dimensity / Snapdragon)": {
                "chassis": "Composite Polycarbonate / Glass Back",
                "logic": "Modular Daughterboard & Main FPC Flex",
                "battery": "Li-Po Fast Charge (4.45V)",
                "diag": "Android Debug Bridge (ADB) / Fastboot",
            },
            "Apple iPad Pro 12.9 (M2 Silicon)": {
                "chassis": "Large Aluminum Unibody Slab",
                "logic": "Apple M-Series Desktop Silicon on PCB",
                "battery": "Dual-Cell High-Wh Li-Po Pack (3.85V)",
                "diag": "Thunderbolt / USB4 / Apple DFU",
            },
            "Apple iPad Air / Mini (M1 / A15)": {
                "chassis": "Ultra-Thin Anodized Aluminum Enclosure",
                "logic": "Integrated Logic Board / Touch ID Top Button",
                "battery": "Li-Po Multi-Cell Assembly (3.78V)",
                "diag": "USB-C Host / DFU Mode",
            },
            "Samsung Galaxy Tab S9 (Snapdragon)": {
                "chassis": "Armor Aluminum (IP68 Tablet Rating)",
                "logic": "Snapdragon SoC / S-Pen Digitizer Layer",
                "battery": "High-Capacity Li-Po (45W Charging)",
                "diag": "USB 3.2 / Samsung Download Mode",
            },
            "Windows 11 Ultrabook (Intel Core Ultra)": {
                "chassis": "CNC Magnesium-Aluminum Clamshell",
                "logic": "x86 Motherboard / Modular NVMe M.2",
                "battery": "4-Cell Lithium Polymer (11.4V)",
                "diag": "Thunderbolt 4 / UEFI Diagnostics",
            },
            "Gaming Laptop (Core i9 / Ryzen 9 + RTX GPU)": {
                "chassis": "Reinforced Plastic & Alloy Thermal Chassis",
                "logic": "High-TDP VRM Multi-Phase Logic Board",
                "battery": "4-Cell / 6-Cell 99.9Wh Pack (15.2V)",
                "diag": "Dedicated Barrel / USB-PD / BIOS Setup",
            },
            "Business Laptop (Lenovo ThinkPad / Dell XPS)": {
                "chassis": "Carbon Fiber & Magnesium Roll Cage",
                "logic": "Enterprise TPM 2.0 / Modular RAM & SSD",
                "battery": "Internal Dual-Battery System (11.55V)",
                "diag": "Lenovo Vantage / Dell ePSA Diagnostics",
            },
            "Desktop Workstation / Custom Rig": {
                "chassis": "ATX / Micro-ATX Modular Steel Tower",
                "logic": "Full ATX Socket Motherboard / PCIe 5.0",
                "battery": "CR2032 CMOS Lithium Coin Cell (3.0V)",
                "diag": "POST Code Display / Clear CMOS Jumper",
            },
            "Apple MacBook Pro 16 (M3 Max Silicon)": {
                "chassis": "Anodized Aluminum Unibody Clamshell",
                "logic": "Apple Unified SoC / Integrated NAND",
                "battery": "6-Cell High-Density Pouch (11.47V, 100Wh)",
                "diag": "Thunderbolt 4 / Apple Configurator DFU",
            },
            "Apple MacBook Air 13 / 15 (M2 / M3)": {
                "chassis": "Fanless Ultra-Thin Aluminum Unibody",
                "logic": "Passive Cooled Apple Silicon Mainboard",
                "battery": "52.6Wh Li-Po Pouch Assembly",
                "diag": "MagSafe 3 / Thunderbolt DFU Mode",
            },
            "Legacy Intel MacBook Pro (Core i7 / T2 Chip)": {
                "chassis": "Aluminum Unibody with Dual Cooling Fans",
                "logic": "Intel Core i7/i9 + Apple T2 Security Chip",
                "battery": "Glued Multi-Cell Li-Ion Pack (11.4V)",
                "diag": "Target Disk Mode / DFU Rework",
            },
            "Custom IoT Device / Embedded Board (ARM Cortex / ESP32)": {
                "chassis": "3D-Printed / Acrylic Enclosure",
                "logic": "Single-Board Microcontroller / Exposed GPIOs",
                "battery": "Single 18650 Li-Ion Cell (3.7V - 4.2V)",
                "diag": "UART Serial Terminal (115200 Baud) / JTAG",
            },
            "Handheld Console (Steam Deck / Nintendo Switch)": {
                "chassis": "Ergonomic Textured Plastic with Thumbsticks",
                "logic": "APU System-on-Chip with Heatpipe & Micro-Fan",
                "battery": "2-Cell Li-Ion Battery (7.7V / 40Wh)",
                "diag": "USB-C Recovery / RCM Payload Injector",
            },
            "Other Generic Electronics Workbench Target": {
                "chassis": "Universal Electronics Device Housing",
                "logic": "Generic Multi-Layer PCB / Surface Mount",
                "battery": "Rechargeable Secondary Cell (Li-Ion / NiMH)",
                "diag": "Oscilloscope Probe / Digital Multimeter",
            },
        }

        current_spec = dev_specs_db.get(dev_type, dev_specs_db["Apple iPhone 15 Pro (A17 Pro)"])

        st.markdown(
            f"""
                <div class="spec-row">
                    <span class="spec-key">Chassis Form Factor:</span>
                    <span class="spec-val">{current_spec['chassis']}</span>
                </div>
                <div class="spec-row">
                    <span class="spec-key">Logic Architecture:</span>
                    <span class="spec-val">{current_spec['logic']}</span>
                </div>
                <div class="spec-row">
                    <span class="spec-key">Battery Chemistry:</span>
                    <span class="spec-val">{current_spec['battery']}</span>
                </div>
                <div class="spec-row">
                    <span class="spec-key">Diagnostic Interface:</span>
                    <span class="spec-val" style="color: #34D399;">{current_spec['diag']}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("##### 🔍 Quick Component Symptom Injector")
        st.caption("Click any component to auto-populate defect complaints:")
        
        c_pills = [
            ("🔋 Swollen Battery", "The battery is visibly swollen with bulging back cover and the screen is lifting off the frame."),
            ("📱 Black Screen with Sound", "The screen is completely black with no display, but phone vibrates and ringtone plays with audio."),
            ("📷 Shaking OIS Camera", "The camera lens is buzzing and rattling violently with blurry autofocus that wont focus."),
            ("🔌 Wobbly USB-C Port", "The phone wont charge unless I bend the cable and the charging port is loose and wobbly."),
            ("🔄 Storage Bootloop", "The phone is restarting endlessly in a boot loop and showed a storage full warning right before crashing."),
        ]
        
        for p_label, p_text in c_pills:
            if st.button(p_label, use_container_width=True, key=f"quick_{p_label}"):
                st.session_state.last_query = p_text
                st.session_state.active_symptoms.clear()
                st.rerun()

    with col_bench_triage:
        st.markdown("##### 🎙️ Customer Defect Statement / Hardware Malfunction Log")
        st.caption("Describe the device failure in natural English (e.g. power, display, audio, thermals, touch):")

        user_input = st.text_area(
            "Customer Statement",
            value=st.session_state.last_query,
            placeholder="e.g. My phone battery drains rapidly within 2 hours, the phone gets hot, and it won't charge properly.",
            height=110,
            label_visibility="collapsed",
        )

        col_act1, col_act2, col_act3 = st.columns([3, 2, 3])
        with col_act1:
            run_eval = st.button("🚀 INITIATE HARDWARE SCAN", type="primary", use_container_width=True)
        with col_act2:
            if st.button("🧹 RESET BENCH", use_container_width=True):
                st.session_state.active_symptoms.clear()
                st.session_state.last_query = ""
                inference_engine.reset_working_memory()
                st.rerun()

        # Diagnostic Processing
        if run_eval and user_input.strip():
            st.session_state.last_query = user_input.strip()

            with st.spinner("Processing syntactic tokens, WordNet lemmatization, and token-set matching..."):
                nlp_res = nlp_processor.extract_symptoms(user_input)
                intent = nlp_processor.detect_intent(user_input)

            if intent == "EXPLAIN_CONCEPT":
                st.info("💡 **Technical Component Inquiry Recognized:** Querying 300 engineering assertions.")
                concept_res = nlp_processor.search_knowledge_base_concept(user_input)
                if concept_res["assertions"]:
                    for a in concept_res["assertions"]:
                        st.success(f"**[{a['assertion_id']}] {a['subject']}** ({a['category']})\n\n{a['fact']}")
                else:
                    st.warning(f"No specific assertion match found for '{concept_res['query_subject']}'.")
            else:
                extracted = set(nlp_res["symptom_keys"])
                active_symptoms = list(extracted.union(st.session_state.active_symptoms))

                if not active_symptoms:
                    st.warning("⚠️ No recognized device symptoms extracted. Try: 'wont charge', 'battery draining fast', 'screen flickering', 'camera wont focus', 'overheating', 'crashing', 'wont turn on'.")
                else:
                    inference_engine.reset_working_memory()
                    inference_engine.add_facts(active_symptoms)
                    results = inference_engine.forward_chain()

                    # Sensor Probes Display
                    st.markdown("---")
                    st.markdown("##### 📡 Active Diagnostic Sensor Flags")
                    sensor_chips = " ".join([f'<span class="comp-pill" style="border-left: 3px solid #A855F7;">🟢 {s.replace("_", " ").title()}</span>' for s in active_symptoms])
                    st.markdown(sensor_chips, unsafe_allow_html=True)

                    st.markdown(f"#### 🛠️ Isolated Hardware Service Tickets ({len(results)} Candidates)")

                    if not results:
                        st.info("No single rule preconditions fully met. Proceed to the Bench Inspection Checklist below.")
                    else:
                        for i, r in enumerate(results[:4]):
                            t_lvl, t_cls, t_desc, t_time, t_tools = get_tier_info(r.fault_name)

                            st.markdown(
                                f"""
                                <div class="repair-ticket">
                                    <div class="ticket-header">
                                        <div>
                                            <div class="ticket-id">SERVICE TICKET #FIX-{abs(hash(r.fault_name)) % 9000 + 1000} &bull; PRIORITY #{i+1}</div>
                                            <div class="ticket-title">{r.fault_name}</div>
                                        </div>
                                        <div style="display: flex; gap: 8px; align-items: center;">
                                            <span class="tier-badge {t_cls}">{t_lvl}</span>
                                            <span style="background: rgba(168, 85, 247, 0.2); color: #C084FC; padding: 4px 10px; border-radius: 6px; font-size: 0.75rem; font-weight: 700;">{r.category}</span>
                                        </div>
                                    </div>
                                    <div class="ticket-meta-row">
                                        <span class="ticket-chip">Diagnostic Certainty: <strong style="color: #A855F7;">{r.percentage}</strong> ({r.confidence_level})</span>
                                        <span class="ticket-chip">Service Time: <strong>{t_time}</strong></span>
                                        <span class="ticket-chip">Urgency: {r.severity_badge}</span>
                                        <span class="ticket-chip">Rules Fired: <strong>{len(r.firing_rules)}</strong></span>
                                    </div>
                                    <div style="margin-top: 10px; font-size: 0.8rem; color: #94A3B8;">
                                        <strong>Required Toolkit:</strong> {t_tools}
                                    </div>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )

                            # High-Tech Certainty Meter
                            st.progress(max(0.0, min(1.0, r.certainty_factor)))

                            with st.expander(f"🛠️ View Full Repair Protocol & Technical Analysis for '{r.fault_name}'"):
                                exp_payload = explanation_engine.explain_diagnosis(r)
                                st.markdown(explanation_engine.format_explanation_markdown(exp_payload))




# =============================================================================
# TAB 2: ROOT-CAUSE PROVER (BACKWARD CHAINING)
# =============================================================================
with tab_prover:
    st.markdown("### 🎯 Goal-Driven Backward Chaining Prover")
    st.caption("Select a suspected hardware failure hypothesis to prove satisfied vs. missing preconditions.")

    all_faults = sorted(list(set(r["conclusion"] for r in kb_rules)))

    col_h_sel, col_h_btn = st.columns([7, 3])
    with col_h_sel:
        target_h = st.selectbox("Target Hardware Failure Hypothesis:", all_faults, index=0)
    with col_h_btn:
        st.write("")
        st.write("")
        exec_proof = st.button("🔬 RUN FORMAL PROOF", type="primary", use_container_width=True)

    st.markdown("#### Select Known Device Indicators Observed on Bench:")
    confirmed_facts = st.multiselect(
        "Confirmed Symptoms in Working Memory:",
        options=sorted(list(kb_symptoms.keys())),
        format_func=lambda s: f"{s.replace('_', ' ').title()} — {kb_symptoms[s].get('description', '')}",
        default=["device_wont_charge"],
    )

    if exec_proof:
        inference_engine.reset_working_memory()
        inference_engine.add_facts(confirmed_facts)
        proof = inference_engine.backward_chain(target_h)

        st.markdown("---")
        col_st1, col_st2, col_st3 = st.columns(3)
        with col_st1:
            st.metric("Hypothesis Proof Status", "CONFIRMED" if proof["is_confirmed"] else "UNPROVEN / PARTIAL")
        with col_st2:
            st.metric("Evidence Support Ratio", proof["support_percentage"])
        with col_st3:
            st.metric("Supporting Rules in KB", proof["supporting_rules_count"])

        col_sat, col_mis = st.columns(2)
        with col_sat:
            st.markdown("##### ✅ Satisfied Preconditions (Present in Device)")
            if proof["satisfied_symptoms"]:
                for s in proof["satisfied_symptoms"]:
                    st.success(f"✔ {s.replace('_', ' ').title()}")
            else:
                st.warning("No preconditions currently satisfied.")

        with col_mis:
            st.markdown("##### ❌ Missing Evidence Required for 100% Confirmation")
            if proof["missing_symptoms_to_verify"]:
                for m in proof["missing_symptoms_to_verify"]:
                    st.error(f"✖ {m.replace('_', ' ').title()} — *Required by supporting rule*")
            else:
                st.success("All preconditions satisfied! Fault is verified.")


# =============================================================================
# TAB 3: SPECIFICATION REPOSITORY
# =============================================================================
with tab_docs:
    st.markdown("### 📚 Device Engineering Knowledge Repository")
    db_choice = st.radio("Browse Repository Domain:", ["🔍 50 Diagnostic Probes", "📜 100 Diagnostic IF-THEN Rules", "📖 300 Assertions", "🛠️ 10 Device Repair Protocols"], horizontal=True)

    if db_choice == "🔍 50 Diagnostic Probes":
        st.markdown("#### 📡 50 Hardware & Software Diagnostic Probes (Sensor Flags)")
        st.caption("Active telemetry probes, defect indicators, and sensor channels monitored across 10 consumer hardware subsystems.")

        col_pr1, col_pr2 = st.columns([1, 1])
        with col_pr1:
            probe_cat = st.selectbox(
                "Filter Probe Subsystem:",
                ["All Subsystems"] + sorted(list(set(s.get("category", "General") for s in kb_symptoms.values()))),
            )
        with col_pr2:
            search_pr = st.text_input("Search 50 Probes by symptom or keyword:", "")

        filtered_probes = {
            k: v for k, v in kb_symptoms.items()
            if (probe_cat == "All Subsystems" or v.get("category") == probe_cat)
            and (not search_pr.strip() or search_pr.strip().lower() in k.lower() or search_pr.strip().lower() in v.get("description", "").lower())
        }

        st.caption(f"Displaying {len(filtered_probes)} of {len(kb_symptoms)} diagnostic probes")

        with st.container(height=480):
            for k, v in filtered_probes.items():
                kw_str = ", ".join(v.get("keywords", [])[:4])
                st.markdown(
                    f"""
                    <div style="background: rgba(22, 17, 36, 0.85); border-left: 3px solid #A855F7; border: 1px solid rgba(168, 85, 247, 0.25); border-left-width: 4px; padding: 12px 16px; border-radius: 8px; margin-bottom: 10px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
                            <strong style="color: #E9D5FF; font-size: 0.95rem;">🔬 {k.replace('_', ' ').title()}</strong>
                            <span style="font-size: 0.72rem; color: #C084FC; background: rgba(168, 85, 247, 0.15); border: 1px solid rgba(168, 85, 247, 0.3); padding: 2px 8px; border-radius: 4px; text-transform: uppercase; font-family: 'JetBrains Mono', monospace;">{v.get('category', 'Hardware')}</span>
                        </div>
                        <div style="color: #CBD5E1; margin-top: 6px; font-size: 0.85rem;">{v.get('description', '')}</div>
                        <div style="color: #94A3B8; font-size: 0.75rem; margin-top: 6px; font-family: 'JetBrains Mono', monospace;">
                            <strong>Trigger Keywords:</strong> <em>{kw_str}</em>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    elif db_choice == "📜 100 Diagnostic IF-THEN Rules":
        sys_filter = st.selectbox("Filter Subsystem:", ["All Subsystems"] + sorted(list(set(r["category"] for r in kb_rules))))
        search_r = st.text_input("Filter rules by keyword:", "")

        shown_rules = kb_rules
        if sys_filter != "All Subsystems":
            shown_rules = [r for r in shown_rules if r["category"] == sys_filter]
        if search_r.strip():
            kw = search_r.strip().lower()
            shown_rules = [r for r in shown_rules if kw in r["conclusion"].lower() or any(kw in c.lower() for c in r["conditions"])]

        st.caption(f"Showing {len(shown_rules)} of {len(kb_rules)} device rules")
        for r in shown_rules:
            with st.expander(f"[{r['rule_id']}] {r['conclusion']} — {r['category']} ({r['severity']})"):
                st.code(f"IF {' AND '.join(r['conditions'])} THEN {r['conclusion']}", language="text")
                st.write(f"**Certainty:** {r['certainty_factor']} ({r['certainty_factor']*100:.0f}%) | **Severity:** {get_severity_badge(r['severity'])}")
                st.write(f"**Technical Rationale:** {r['explanation']}")

    elif db_choice == "📖 300 Assertions":
        ass_filter = st.selectbox("Filter Category:", ["All Categories"] + sorted(list(set(a["category"] for a in kb_assertions))))
        search_a = st.text_input("Search 300 technical hardware assertions:", "")

        shown_ass = kb_assertions
        if ass_filter != "All Categories":
            shown_ass = [a for a in shown_ass if a["category"] == ass_filter]
        if search_a.strip():
            kw = search_a.strip().lower()
            shown_ass = [a for a in shown_ass if kw in a["subject"].lower() or kw in a["fact"].lower()]

        st.caption(f"Showing {len(shown_ass)} of {len(kb_assertions)} domain assertions")
        for a in shown_ass:
            st.markdown(
                f"""
                <div style="background: rgba(36, 27, 59, 0.5); border-left: 4px solid #A855F7; padding: 12px 16px; margin: 8px 0; border-radius: 6px;">
                    <strong style="color: #E9D5FF;">[{a['assertion_id']}] {a['subject']}</strong> <em>({a['category']})</em><br/>
                    <span style="color: #CBD5E1; font-size: 0.95rem;">{a['fact']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    else:
        st.markdown("#### 🛠️ Workshop Repair Playbooks across 10 Device Systems")
        for sys_name, pbook in kb_countermeasures.items():
            with st.expander(f"🔧 {sys_name} — Priority: {pbook.get('priority', 'Moderate')}"):
                st.markdown(f"**Safety:** *{pbook.get('safety_warning', '')}*")
                st.markdown(f"**Tools Required:** `{', '.join(pbook.get('tools_required', []))}`")
                st.markdown("**Service Steps:**")
                for step in pbook.get("steps", []):
                    st.markdown(f"- {step}")


# =============================================================================
# TAB 4: PRE-CONFIGURED BENCHMARK INCIDENTS
# =============================================================================
with tab_cases:
    st.markdown("### 🧪 Pre-Configured Benchmark Scenarios")
    st.caption("1-Click device breakdown incidents pre-configured for live university demonstration.")

    cases = [
        ("Dangerous Swollen Battery & Pouch Expansion", "The screen is lifting off the frame and the battery is visibly swollen with bulging back cover.", "Critical Lithium-Ion Battery Delamination & Gas Expansion"),
        ("Blown Display Backlight (Black Screen with Sound)", "The screen is completely black with no display, but phone vibrates and ringtone plays with audio.", "Blown Display Backlight Fuse or Broken OLED Substrate"),
        ("Motorcycle Handlebar Vibration OIS Failure", "The camera lens is buzzing and rattling violently with blurry autofocus that wont focus.", "Complete Camera Optical Module Structural Failure"),
        ("Corroded Charging Port & Contact Splaying", "The phone wont charge unless I bend the cable and the charging port is loose and wobbly.", "Damaged USB-C or Lightning Port Daughterboard"),
        ("Critical Full Storage Infinite Bootloop", "The phone is restarting endlessly in a boot loop and showed a storage full warning right before crashing.", "Critical Storage Full Bootloop (White Apple / Boot Stalling)"),
    ]

    for title, desc, expected_fault in cases:
        st.markdown(
            f"""
            <div style="background: rgba(28, 21, 46, 0.8); border: 1px solid rgba(168, 85, 247, 0.25); border-radius: 12px; padding: 16px 20px; margin: 12px 0;">
                <h4 style="margin: 0; color: #C084FC;">{title}</h4>
                <p style="margin: 6px 0; color: #E2E8F0;"><em>"{desc}"</em></p>
                <span style="font-size: 0.85rem; color: #94A3B8;">Expected Diagnosis: <strong style="color: #34D399;">{expected_fault}</strong></span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(f"⚡ LOAD {title.upper()}", key=f"case_btn_{title}"):
            st.session_state.last_query = desc
            st.session_state.active_symptoms.clear()
            st.success("Benchmark loaded! Return to Tab 1 (ACTIVE REPAIR BENCH) to view the real-time scan.")
