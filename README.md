# Project Report
## Project Title: PhoneFix AI — Smartphone & PC Hardware/Software Fault Isolation & Diagnostic Expert System

- **Technology: ** Python 3.10+, Streamlit, NLTK, MYCIN Certainty Factor Algebra
- **Development Environment: ** Visual Studio Code (VS Code), Windows OS

## 1. Executive Summary & Abstract
Modern consumer electronics—specifically smartphones, tablets, and personal computers—integrate ultra-dense system-on-chip (SoC) architectures, multi-rail power management integrated circuits (PMICs), high-density NAND flash storage, and microscopic sensors. When failures occur, consumer diagnosis is plagued by ambiguous symptoms (e.g. bootloops, unexpected battery drain, black screens, or thermal throttling).

**PhoneFix AI** is an industrial-grade **Artificial Narrow Intelligence (ANI)** Knowledge-Based Expert System engineered to provide transparent, mathematically rigorous hardware and software fault isolation. Operating on a formal knowledge base of **100 production IF-THEN rules**, **300 domain engineering assertions**, and **50 discrete hardware symptoms**, PhoneFix AI combines:
1. **Data-Driven Forward Chaining:** Infers probable hardware and software faults from natural language user input.
2. **Goal-Driven Backward Chaining:** Proves or disproves suspected component failures by verifying satisfied versus missing preconditions.
3. **MYCIN Certainty Factor Algebra:** Mathematically combines uncertain, multi-symptom evidence ($CF = CF_1 + CF_2 \times (1 - CF_1)$).
4. **Natural Language Processing (NLP) Pipeline:** Employs NLTK WordNet lemmatization and lemmatized token-set subset verification to parse colloquial customer complaints.
5. **Auditable Explanation Facility:** Generates transparent "WHY" and "HOW" explanations detailing exact rule firings, physical failure mechanisms, required repair tools, and safety warnings.

---

## 2. Artificial Narrow Intelligence (ANI) Theoretical Foundation
Expert Systems represent the pinnacle of classical **symbolic artificial intelligence**. Unlike modern deep learning models—which act as opaque black boxes susceptible to hallucination and require thousands of training samples—Knowledge-Based Expert Systems feature:
* **Separation of Knowledge and Inference:** The domain expertise (Knowledge Base) is decoupled from the execution logic (Inference Engine), allowing seamless updates without code refactoring.
* **Deterministic Explainability:** Every isolated fault links directly to audited physical engineering rules and circuit tolerances.
* **Zero Training Data Dependency:** Operates immediately from first principles of electrical engineering, semiconductor physics, and operating system kernels.

---

## 3. Comprehensive System Architecture & Data Flow

### 3.1 Architectural Pipeline Diagram
The system follows a classical decoupled three-tier expert system architecture:

```
+-----------------------------------------------------------------------------------+
|                           PRESENTATION & USER INTERACTION                         |
|      Apple Genius Bar & iFixit Silicon Workbench Interface (Streamlit Dashboard)   |
|   - Customer Defect Text Area             - Platform Selector (iPhone/Android/Mac)|
|   - Component Quick-Select Injector       - Battery Health & Wear Index Slider    |
+-----------------------------------------------------------------------------------+
                                        | Natural Language Query
                                        v
+-----------------------------------------------------------------------------------+
|                        NATURAL LANGUAGE PROCESSING ENGINE                         |
|   - Text Normalization & Punctuation Cleaning                                     |
|   - Dual WordNet Noun/Verb Lemmatization (NLTK)                                   |
|   - Plural Tech Stemmer                                                           |
|   - Lemmatized Token-Set Subset Matcher: Tokens(Keyword) ⊆ Tokens(Input)          |
|   - Intent Classifier: DIAGNOSE_ISSUE vs. EXPLAIN_CONCEPT                         |
+-----------------------------------------------------------------------------------+
                                        | Verified Symptoms
                                        v
+-----------------------------------------------------------------------------------+
|                        DYNAMIC WORKING MEMORY (FACT BASE)                         |
|   - Active Device Indicators (e.g. {'rapid_battery_drain', 'device_overheating'}) |
|   - Platform Configuration (Device Model, OS Version, Battery Cell Health Index)  |
+-----------------------------------------------------------------------------------+
             |                                                  |
             | Forward Chaining                                 | Backward Chaining
             v (Data-Driven Triage)                             v (Goal-Driven Proof)
+----------------------------------+       +----------------------------------------+
|      FORWARD CHAINING ENGINE     |       |        BACKWARD CHAINING PROVER        |
| - Precondition Pattern Matching  |       | - Target Fault Hypothesis Selection    |
| - Filters 100 IF-THEN Rules      |       | - Identifies Satisfied Preconditions   |
| - Triggers Active Rule Firings   |       | - Pinpoints Missing Evidence Needed    |
+----------------------------------+       +----------------------------------------+
             |                                                  |
             +-------------------------+------------------------+
                                       |
                                       v
+-----------------------------------------------------------------------------------+
|                         MYCIN CERTAINTY FACTOR ALGEBRA                            |
|   - Combines Multi-Rule Corroborating Evidence:                                   |
|     CF_combined = CF1 + CF2 * (1 - CF1)                                           |
|   - Quantitative to Qualitative Confidence Level Mapping (Definitive to Low)      |
+-----------------------------------------------------------------------------------+
                                       |
                                       v
+-----------------------------------------------------------------------------------+
|                        EXPLANATION & WORK ORDER FACILITY                          |
|   - Transparent "WHY" Deduction (Physical failure mechanism & firing rules)       |
|   - Transparent "HOW" Verification (Rule preconditions satisfied vs. missing)     |
|   - Service Ticket Generator: Part IDs, Repair Tiers (Level 1/2/3), Toolkits      |
+-----------------------------------------------------------------------------------+
                                       |
                                       v
+-----------------------------------------------------------------------------------+
|                         FORMAL KNOWLEDGE BASE REPOSITORY                          |
|   [100 IF-THEN Rules]       [300 Engineering Assertions]    [10 Repair Playbooks] |
|   (rules.json)              (assertions.json)               (countermeasures.json)|
+-----------------------------------------------------------------------------------+
```

### 3.2 Key Architectural Subsystems
1. **Natural Language Interface (NLI):** Converts unstructured user text into structured symbolic symptom tokens, handling syntax noise, filler words, and misspellings.
2. **Working Memory / Fact Base:** The dynamic runtime cache holding current confirmed symptoms, sensor flags, and platform parameters for the active session.
3. **Inference Engine:** The reasoning core that executes both data-driven forward deduction (symptoms $\to$ faults) and goal-driven backward verification (fault $\to$ proof of symptoms).
4. **Uncertainty Reasoner:** Implements Shortliffe's MYCIN certainty model to combine probabilistic weights without stochastic distortion.
5. **Explanation Facility:** Exposes the complete inference chain, allowing technicians and professors to inspect the mathematical and physical basis of every diagnosis.
6. **Knowledge Base Repository:** Encapsulates 100 formal rules, 300 technical assertions, and 10 repair playbooks stored as UTF-8 JSON files.

---

## 4. Knowledge Base Specification

### 4.1 Ten Domain Subsystems
PhoneFix AI categorizes device failures across 10 distinct hardware and software subsystems:
1. **Battery & Power:** Li-Ion chemistry degradation, swollen pouches, PMIC failures, VBUS shorts, charging port splaying.
2. **Display & Touch:** OLED delamination, backlight fuse blowouts, ITO digitizer fractures, ghost touch, green line defects.
3. **Performance & Thermal:** Thermal paste dry-out, vapor chamber failure, DVFS frequency capping, low-memory thrashing.
4. **Connectivity & Networking:** Wi-Fi/Bluetooth combo chip failure, baseband modem death, U.FL micro-coax disconnections.
5. **Storage & Memory:** NAND flash controller degradation, APFS/ext4 metadata fragmentation, UFS bad blocks, low-storage bootloops.
6. **Camera & Optical:** Voice Coil Motor (VCM) autofocus jamming, Optical Image Stabilization (OIS) gyro vibration damage, TrueDepth VCSEL faults.
7. **Audio & Microphones:** MEMS microphone membrane failure, SmartPA amplifier clipping, blown speaker voice coils, audio codec fractures.
8. **OS & Software:** Bootloops, kernel panics, Windows BSODs, missing crypto boot keys, recovery mode fallback.
9. **Mobile Security & Malware:** Accessibility service abuse, tapjacking overlays, adware Trojans, crypto-mining daemons, jailbreak detection.
10. **Physical Hardware & Sensors:** Liquid Contact Indicator (LCI) trips, tactile dome switch collapse, ultrasonic biometrics, IP68 gasket breaches.

### 4.2 Metrics & Knowledge Representation
* **Formal Production Rules:** Exactly **100 IF-THEN rules** (`RULE_001` through `RULE_100`).
* **Domain Engineering Assertions:** Exactly **300 technical assertions** (`FACT_001` through `FACT_300`) detailing operating voltages, frequencies, tolerances, and physical failure thresholds.
* **Verified Sensor Symptoms:** Exactly **50 symptoms** with comprehensive colloquial keyword and regex mappings.
* **Repair Playbooks:** Exactly **10 repair playbooks** with toolkits and safety guidelines.

---

## 5. Inference Engine Design & MYCIN Mathematical Foundations

### 5.1 Forward Chaining (Data-Driven Triage)
When a customer presents a set of symptoms $S \subseteq \text{Symptoms}$, the engine matches them against rule preconditions:
$$\text{IF } c_1 \in S \land c_2 \in S \land \dots \land c_k \in S \implies \text{Conclusion } F \text{ with certainty } CF_r$$

### 5.2 Shortliffe's MYCIN Certainty Factor Algebra
When multiple independent rules $R_1, R_2, \dots, R_n$ fire for the same fault conclusion $F$, their certainty factors are combined iteratively using the classic MYCIN formula:
$$CF_{\text{combined}}(CF_1, CF_2) = \begin{cases} 
CF_1 + CF_2 \times (1 - CF_1) & \text{if } CF_1, CF_2 \ge 0 \\
CF_1 + CF_2 \times (1 + CF_1) & \text{if } CF_1, CF_2 < 0 \\
\frac{CF_1 + CF_2}{1 - \min(|CF_1|, |CF_2|)} & \text{otherwise}
\end{cases}$$

This ensures that corroborating evidence monotonically increases diagnostic confidence towards $1.0$ (100%) without ever exceeding the mathematical boundary.

### 5.3 Backward Chaining (Goal-Driven Prover)
Given a target hypothesis $H$, the backward chaining engine searches for rules where $\text{Conclusion}(R) = H$. For each supporting rule, it computes:
* **Satisfied Preconditions:** $C_{\text{satisfied}} = \{c \in \text{Conditions}(R) \mid c \in \text{Memory}\}$
* **Missing Preconditions:** $C_{\text{missing}} = \{c \in \text{Conditions}(R) \mid c \notin \text{Memory}\}$
* **Proof Status:** Confirmed if $\exists R$ such that $C_{\text{missing}} = \emptyset$; otherwise unproven/partial with calculated support ratio.

---

## 6. Natural Language Processing (NLP) Pipeline
User statements are rarely phrased as exact technical variables. The NLP pipeline performs:
1. **Text Normalization:** Lowercasing, punctuation stripping, and stopword pruning (preserving negative qualifiers like "not", "no", "down").
2. **Dual WordNet Lemmatization:** Lemmatizes words across both noun (`pos='n'`) and verb (`pos='v'`) categories (e.g. "draining" $\to$ "drain").
3. **Plural Tech Stemmer:** Handles hardware suffixes (e.g. "popups" $\to$ "popup", "cables" $\to$ "cable").
4. **Lemmatized Token-Set Subset Verification:** Evaluates whether keyword tokens form a subset of input tokens:
   $$\text{Tokens}(\text{Keyword}) \subseteq \text{Tokens}(\text{Input})$$
   This enables `"battery is draining fast"` to match `"battery draining fast"` despite the intervening auxiliary verb `"is"`.
5. **Intent Classification:** Detects whether the input is a diagnostic complaint or an educational inquiry (`"what is a vapor chamber?"`), automatically querying the 300 assertions database.

---

## 7. Graphical User Interface Implementation
Implemented in **Streamlit** with custom CSS styling:
* **Aesthetic Theme:** Silicon Valley Clean Tech Lab / Apple Genius Bar workstation (Matte Titanium Dark `#171126`, Neon Violet `#A855F7`, Mint Green `#34D399`).
* **Platform Profiler:** Dedicated dropdown for Apple iPhone/iOS, Android Flagship, Windows 11 PC, and Apple MacBook.
* **Repair Difficulty Badges:** Categorizes findings into **Level 1 Quick DIY** (15 mins), **Level 2 Modular Component Replacement** (45 mins), and **Level 3 Micro-Soldering / Lab Specialist** (2-3 hrs).
* **Four Clean Workspace Tabs:**
  1. ` ACTIVE REPAIR BENCH` — Split-view Hardware Profile + Customer Malfunction Log + Numbered Service Tickets.
  2. ` ROOT-CAUSE PROVER` — Backward Chaining hypothesis verifier.
  3. ` HARDWARE SCHEMATICS & RULES` — Full explorer for 100 Rules, 300 Assertions, and 10 Repair Protocols.
  4. ` 1-CLICK BENCHMARK INCIDENTS` — 1-click real-world hardware breakdown scenarios.

---

## 8. Verification & Automated Test Suite
The automated test suite (`tests/test_phonefix.py`) executes 6 comprehensive test modules:
1. `test_knowledge_base_metrics`: Validates exact counts: 100 rules, 300 assertions, 50 symptoms, 10 countermeasures.
2. `test_mycin_algebra`: Validates mathematical certainty combination formulas across two and three evidence chains.
3. `test_forward_chaining_swollen_battery`: Validates data-driven inference of critical lithium delamination ($CF \ge 0.95$).
4. `test_backward_chaining_proof`: Validates goal-driven hypothesis proof and missing condition isolation.
5. `test_nlp_extraction`: Validates lemmatized token-set matching.
6. `test_nlp_intent_classification`: Validates classification of conceptual questions vs diagnostic reports.

---

## 9. Conclusion & Future Work

### 9.1 Conclusion
The **PhoneFix AI** expert system demonstrates the enduring power, rigor, and practical necessity of classical **Symbolic Artificial Intelligence** in high-consequence technical domains. While modern machine learning dominates perceptual tasks, consumer electronics diagnostics require strict determinism, auditable physical explanations, and zero-tolerance for statistical hallucinations—especially where battery thermal runaway or permanent data loss is concerned.

By successfully synthesizing **100 production rules**, **300 domain assertions**, and **50 verified symptoms** across 10 critical device subsystems, PhoneFix AI achieves:
1. **Explainable AI (XAI):** Every diagnostic work order clearly justifies *why* an isolation conclusion was reached, citing exact physical failure mechanisms and circuit tolerances.
2. **Mathematical Certainty Modeling:** Implementing Shortliffe's Stanford MYCIN algorithm allows the system to smoothly synthesize uncertain, multi-symptom customer inputs into a well-calibrated confidence score.
3. **Decoupled Knowledge Engineering:** The system cleanly separates domain rules from inference logic, allowing new smartphone chips, thermal specs, and failure modes to be added without modifying core algorithms.
4. **Pedagogical Excellence:** Proves the practical viability of Symbolic AI for undergraduate AI education, providing a complete, runnable, and academically defended software artifact.

### 9.2 Future Work
To expand PhoneFix AI beyond its current production scope, future research and engineering trajectories include:
1. **Automated Hardware Telemetry Integration:** Connecting physical digital multimeters (DMM) and thermal imaging cameras via USB-serial/Bluetooth to feed real-time voltage, impedance, and thermographic hotspot data directly into working memory without manual user input.
2. **Interactive PCB Boardview & Schematic Viewer:** Embedding interactive boardview (.BRD / .FZ format) rendering into the Streamlit dashboard, automatically highlighting the exact microscopic capacitors, ICs, and voltage rails identified by the inference engine.
3. **Dynamic Rule Expansion via Machine-Readable Schematics:** Developing an automated ingestion pipeline that parses PDF board schematics and OEM repair manuals into formal JSON production rules.
4. **Embedded Edge Deployment:** Porting the Python inference engine to lightweight microcontrollers (e.g. Raspberry Pi / ESP32) for standalone diagnostic hardware appliances deployed at rural repair benches without internet access.
