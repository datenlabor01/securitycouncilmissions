import streamlit as st
from config import CUSTOM_CSS
from tor_dashboard import render_tor_dashboard
from reports_dashboard import render_reports_dashboard

def render_explainer_sidebar():

    # Put button toward the right
    _, explainer_col = st.columns([8, 1.5])

    with explainer_col:

        with st.popover("ⓘ How it works", use_container_width=True):

            st.markdown("### How does the analysis work?")

            st.markdown(
                """
                The dashboard uses AI to transform information contained in
                Security Council mission documents into structured data for analysis.

                Original text is retained where relevant, while the AI identifies
                and classifies analytical attributes such as themes, actors,
                activities, geographic scope and policy implications.

                **Blue = source document** &nbsp;&nbsp; **Teal = AI-identified information**
                """,
                unsafe_allow_html=True,
            )

            # -------------------------------------------------
            # RECORD EXAMPLE
            # -------------------------------------------------

            st.markdown("#### Example: Analytical record")

            st.markdown(
                """
                <div style="
                    background:#f1f6fb;
                    border-left:4px solid #3b82f6;
                    border-radius:6px;
                    padding:14px 16px;
                    margin-bottom:10px;
                ">
                    <div style="
                        color:#2563eb;
                        font-size:11px;
                        font-weight:700;
                        text-transform:uppercase;
                        letter-spacing:0.7px;
                        margin-bottom:7px;
                    ">
                        📄 ORIGINAL TEXT FROM DOCUMENT
                    </div>

                    <div style="
                        color:#334155;
                        font-size:13px;
                        line-height:1.55;
                        font-style:italic;
                    ">
                        “The Deputy Special Envoy noted that 14 years of conflict
                        had left deep institutional scars, widespread destruction
                        of infrastructure and unresolved housing and property issues,
                        while the humanitarian situation remained dire with diminishing
                        funding for essential programmes.”
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                """
                <div style="
                    background:#edf8f7;
                    border-left:4px solid #0f8b8d;
                    border-radius:6px;
                    padding:14px 16px;
                    margin-bottom:18px;
                    font-size:13px;
                    line-height:1.6;
                    color:#334155;
                ">
                    <div style="
                        color:#0f7c7e;
                        font-size:11px;
                        font-weight:700;
                        text-transform:uppercase;
                        letter-spacing:0.7px;
                        margin-bottom:8px;
                    ">
                        ✦ AI-IDENTIFIED INFORMATION
                    </div>

                    <b>Record type:</b> Situation Assessment<br>
                    <b>Primary theme:</b> Humanitarian Issues<br>
                    <b>Secondary themes:</b> Political Process; Security / Stability<br>
                    <b>Geographic scope:</b> Syrian Arab Republic<br>
                    <b>Actor:</b> Deputy Special Envoy of the Secretary-General for Syria<br>
                    <b>Level of concern:</b> High<br>
                    <b>Action orientation:</b> Assessment<br><br>

                    <b>Political signal:</b><br>
                    Highlights urgent national needs and fragile recovery state in Syria.<br><br>

                    <b>Policy implication:</b><br>
                    Requires sustained humanitarian assistance and funding shift
                    toward early recovery.
                </div>
                """,
                unsafe_allow_html=True,
            )

            # -------------------------------------------------
            # ACTIVITY EXAMPLE
            # -------------------------------------------------

            st.markdown("#### Example: Activity")

            st.markdown(
                """
                <div style="
                    background:#f1f6fb;
                    border-left:4px solid #3b82f6;
                    border-radius:6px;
                    padding:14px 16px;
                    margin-bottom:10px;
                ">
                    <div style="
                        color:#2563eb;
                        font-size:11px;
                        font-weight:700;
                        margin-bottom:7px;
                    ">
                        📄 FROM DOCUMENT
                    </div>

                    <div style="
                        color:#334155;
                        font-size:13px;
                        line-height:1.55;
                        font-style:italic;
                    ">
                        Briefing on Syrian political and security situations by
                        Deputy Special Envoy Najat Rochdi and UNDSS.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                """
                <div style="
                    background:#edf8f7;
                    border-left:4px solid #0f8b8d;
                    border-radius:6px;
                    padding:14px 16px;
                    margin-bottom:18px;
                    font-size:13px;
                    color:#334155;
                ">
                    <div style="
                        color:#0f7c7e;
                        font-size:11px;
                        font-weight:700;
                        margin-bottom:7px;
                    ">
                        ✦ AI IDENTIFIED
                    </div>

                    <b>Activity type:</b> Briefing
                </div>
                """,
                unsafe_allow_html=True,
            )

            # -------------------------------------------------
            # ACTOR EXAMPLE
            # -------------------------------------------------

            st.markdown("#### Example: Actor")

            st.markdown(
                """
                <div style="
                    background:#f1f6fb;
                    border-left:4px solid #3b82f6;
                    border-radius:6px;
                    padding:14px 16px;
                    margin-bottom:10px;
                ">
                    <div style="
                        color:#2563eb;
                        font-size:11px;
                        font-weight:700;
                        margin-bottom:7px;
                    ">
                        📄 FROM DOCUMENT
                    </div>

                    <div style="
                        color:#334155;
                        font-size:13px;
                        font-style:italic;
                    ">
                        Najat Rochdi, Deputy Special Envoy of the
                        Secretary-General for Syria
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                """
                <div style="
                    background:#edf8f7;
                    border-left:4px solid #0f8b8d;
                    border-radius:6px;
                    padding:14px 16px;
                    margin-bottom:18px;
                    font-size:13px;
                    color:#334155;
                ">
                    <div style="
                        color:#0f7c7e;
                        font-size:11px;
                        font-weight:700;
                        margin-bottom:7px;
                    ">
                        ✦ AI IDENTIFIED
                    </div>

                    <b>Actor category:</b> UN Secretariat / Special Envoy
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.warning(
                "AI-generated classifications and analytical fields are "
                "structured analytical outputs and should not be understood "
                "as quotations or official positions contained in the source documents."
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
