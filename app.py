import streamlit as st
from config import CUSTOM_CSS
from tor_dashboard import render_tor_dashboard
from reports_dashboard import render_reports_dashboard

def render_explainer_sidebar():
    st.markdown(
        """
        <style>
        /* Hide checkbox used to control drawer */
        #explainer-toggle {
            display: none;
        }

        /* Open button */
        .explainer-open {
            position: fixed;
            right: 0;
            top: 145px;
            z-index: 999998;

            background: #0f8b8d;
            color: white;

            padding: 12px 10px;
            border-radius: 8px 0 0 8px;

            font-size: 13px;
            font-weight: 700;
            cursor: pointer;

            writing-mode: vertical-rl;
            transform: rotate(180deg);

            box-shadow: -2px 2px 8px rgba(15, 23, 42, 0.15);
        }

        .explainer-open:hover {
            background: #0b7476;
        }

        /* Right drawer */
        .explainer-panel {
            position: fixed;
            top: 0;
            right: -420px;

            width: 390px;
            height: 100vh;

            background: #ffffff;
            border-left: 1px solid #e2e8f0;
            box-shadow: -6px 0 20px rgba(15, 23, 42, 0.12);

            padding: 28px 24px;
            overflow-y: auto;

            z-index: 999999;

            transition: right 0.3s ease;
            box-sizing: border-box;
        }

        /* Open drawer */
        #explainer-toggle:checked ~ .explainer-panel {
            right: 0;
        }

        /* Close button */
        .explainer-close {
            position: absolute;
            top: 18px;
            right: 20px;

            font-size: 24px;
            color: #64748b;
            cursor: pointer;
            line-height: 1;
        }

        .explainer-close:hover {
            color: #0f2942;
        }

        .explainer-title {
            font-size: 22px;
            font-weight: 700;
            color: #0f2942;
            margin-bottom: 12px;
            padding-right: 30px;
        }

        .explainer-intro {
            font-size: 14px;
            line-height: 1.55;
            color: #475569;
            margin-bottom: 24px;
        }

        .example-title {
            font-size: 15px;
            font-weight: 700;
            color: #0f2942;
            margin-top: 24px;
            margin-bottom: 10px;
        }


        /* ORIGINAL SOURCE */

        .source-box {
            background: #f1f6fb;
            border-left: 4px solid #3b82f6;
            border-radius: 6px;
            padding: 14px 16px;
            margin-bottom: 10px;
        }

        .source-label {
            color: #2563eb;
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.7px;
            margin-bottom: 7px;
        }

        .source-text {
            color: #334155;
            font-size: 13px;
            line-height: 1.55;
            font-style: italic;
        }


        /* AI ANALYSIS */

        .ai-box {
            background: #edf8f7;
            border-left: 4px solid #0f8b8d;
            border-radius: 6px;
            padding: 14px 16px;
            margin-bottom: 18px;
        }

        .ai-label {
            color: #0f7c7e;
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.7px;
            margin-bottom: 8px;
        }

        .ai-field {
            font-size: 13px;
            line-height: 1.55;
            color: #334155;
            margin-bottom: 5px;
        }

        .ai-field strong {
            color: #0f2942;
        }


        /* NOTE */

        .explainer-note {
            background: #fff7ed;
            border-left: 4px solid #f97316;
            border-radius: 6px;
            padding: 12px 14px;
            margin-top: 24px;

            color: #9a3412;
            font-size: 12px;
            line-height: 1.5;
        }

        </style>


        <input type="checkbox" id="explainer-toggle">

        <label for="explainer-toggle" class="explainer-open">
            ⓘ How it works
        </label>


        <div class="explainer-panel">

            <label for="explainer-toggle" class="explainer-close">
                ×
            </label>


            <div class="explainer-title">
                How does the analysis work?
            </div>

            <div class="explainer-intro">
                The dashboard uses AI to transform information contained in
                Security Council mission documents into structured data for analysis.

                <br><br>

                Original text is retained where relevant, while the AI identifies
                and classifies analytical attributes such as themes, actors,
                activities, geographic scope and policy implications.

                <br><br>

                The examples below distinguish between
                <strong style="color:#2563eb;">information from the source document</strong>
                and
                <strong style="color:#0f8b8d;">information identified by AI</strong>.
            </div>


            <div class="example-title">
                Example: Analytical record
            </div>

            <div class="source-box">

                <div class="source-label">
                    📄 Original text from document
                </div>

                <div class="source-text">
                    “The Deputy Special Envoy noted that 14 years of conflict had
                    left deep institutional scars, widespread destruction of
                    infrastructure and unresolved housing and property issues,
                    while the humanitarian situation remained dire with diminishing
                    funding for essential programmes.”
                </div>

            </div>


            <div class="ai-box">

                <div class="ai-label">
                    ✦ AI-identified information
                </div>

                <div class="ai-field">
                    <strong>Record type:</strong> Situation Assessment
                </div>

                <div class="ai-field">
                    <strong>Primary theme:</strong> Humanitarian Issues
                </div>

                <div class="ai-field">
                    <strong>Secondary themes:</strong>
                    Political Process; Security / Stability
                </div>

                <div class="ai-field">
                    <strong>Geographic scope:</strong> Syrian Arab Republic
                </div>

                <div class="ai-field">
                    <strong>Actor:</strong>
                    Deputy Special Envoy of the Secretary-General for Syria
                </div>

                <div class="ai-field">
                    <strong>Level of concern:</strong> High
                </div>

                <div class="ai-field">
                    <strong>Action orientation:</strong> Assessment
                </div>

                <div class="ai-field">
                    <strong>Political signal:</strong>
                    Highlights urgent national needs and fragile recovery state in Syria.
                </div>

                <div class="ai-field">
                    <strong>Policy implication:</strong>
                    Requires sustained humanitarian assistance and funding shift
                    toward early recovery.
                </div>

            </div>


            <div class="example-title">
                Example: Activity
            </div>

            <div class="source-box">

                <div class="source-label">
                    📄 Information from document
                </div>

                <div class="source-text">
                    Briefing on Syrian political and security situations by
                    Deputy Special Envoy Najat Rochdi and UNDSS.
                </div>

            </div>

            <div class="ai-box">

                <div class="ai-label">
                    ✦ AI-identified information
                </div>

                <div class="ai-field">
                    <strong>Activity type:</strong> Briefing
                </div>

            </div>


            <div class="example-title">
                Example: Actor
            </div>

            <div class="source-box">

                <div class="source-label">
                    📄 Information from document
                </div>

                <div class="source-text">
                    Najat Rochdi, Deputy Special Envoy of the
                    Secretary-General for Syria
                </div>

            </div>

            <div class="ai-box">

                <div class="ai-label">
                    ✦ AI-identified information
                </div>

                <div class="ai-field">
                    <strong>Actor category:</strong>
                    UN Secretariat / Special Envoy
                </div>

            </div>


            <div class="explainer-note">
                <strong>Note:</strong>
                AI-generated classifications and analytical fields are structured
                analytical outputs. They should not be understood as quotations
                or official positions contained in the source documents.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# Page Setup
# --------------------------------------------------
st.set_page_config(
    page_title="Security Council Missions Dashboard",
    page_icon="🌐",
    layout="wide"
)

# Apply CSS
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# App Header
st.markdown(
    """
    <div class="dashboard-title">🌐 Security Council Missions Dashboard</div>
    <div class="dashboard-subtitle">
    AI-generated analysis for Security Council Missions.
    </div>
    """,
    unsafe_allow_html=True
)

render_explainer_sidebar()

# --------------------------------------------------
# Tabs
# --------------------------------------------------
main_tab_1, main_tab_2 = st.tabs(
    [
        "Mission TOR Objectives",
        "Mission Reports Analytics"
    ]
)

with main_tab_1:
    render_tor_dashboard()

with main_tab_2:
    render_reports_dashboard()
