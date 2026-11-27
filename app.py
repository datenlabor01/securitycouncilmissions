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
                        st.write(
                "The dashboard uses AI to transform information contained in "
                "Security Council mission documents into structured data for analysis by summarizing, categorizing and extracting information."
            )

                        st.write(
                "For the analysis, the original text is retained where relevant, while the AI identifies "
                "and classifies analytical attributes such as themes, actors, "
                "activities, geographic scope and policy implications."
            )

                        st.caption("📄 SOURCE DOCUMENT  →  🤖 AI-IDENTIFIED INFORMATION")

                        st.divider()

            # -----------------------------------------
            # ANALYTICAL RECORD
            # -----------------------------------------

                        st.markdown("#### Example 1: Extracting an Analytical Record mentioned in the Mission documentation")

                        st.info(
                """📄 **ORIGINAL TEXT FROM DOCUMENT**

*“The Deputy Special Envoy noted that 14 years of conflict had left deep institutional scars, widespread destruction of infrastructure and unresolved housing and property issues, while the humanitarian situation remained dire with diminishing funding for essential programmes.”*"""
            )

                        st.success(
                """🤖 **AI-IDENTIFIED INFORMATION**

**Record type:** Situation Assessment

**Primary theme:** Humanitarian Issues

**Secondary themes:** Political Process; Security / Stability

**Geographic scope:** Syrian Arab Republic

**Actor:** Deputy Special Envoy of the Secretary-General for Syria

**Level of concern:** High

**Action orientation:** Assessment

**Political signal:** Highlights urgent national needs and fragile recovery state in Syria.

**Policy implication:** Requires sustained humanitarian assistance and funding shift toward early recovery."""
            )

                        st.divider()

            # -----------------------------------------
            # ACTIVITY
            # -----------------------------------------

                        st.markdown("#### Example 2: Extracting an Activity the Mission undertook")

                        st.info(
                """📄 **INFORMATION FROM DOCUMENT**

*Briefing on Syrian political and security situations by Deputy Special Envoy Najat Rochdi and UNDSS.*"""
            )

                        st.success(
                """🤖 **AI IDENTIFIED**

**Activity type:** Briefing"""
            )

                        st.divider()

            # -----------------------------------------
            # ACTOR
            # -----------------------------------------

                        st.markdown("#### Example 3: Extracting Actors the Mission interacted with")

                        st.info(
                """📄 **INFORMATION FROM DOCUMENT**

*Najat Rochdi, Deputy Special Envoy of the Secretary-General for Syria*"""
            )

                        st.success(
                """🤖 **AI IDENTIFIED**

**Actor category:** UN Secretariat / Special Envoy"""
            )

                        st.divider()

                        st.warning(
                "AI-generated classifications and analytical fields are "
                "structured analytical outputs. They should not be understood "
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
