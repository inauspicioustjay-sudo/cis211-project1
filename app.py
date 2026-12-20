"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Learning Portfolio")
    st.caption("Student demonstration. Use a fictional persona or a public alias.")
    # TODO 3: Add your introduction, a list of at least four skills displayed
    # with a loop, and a profile dictionary with three labeled key-value pairs.
    st.info("Starter Home page: replace this message with your content.")


def coursework_page():
    st.title("Coursework Showcase")
    # TODO 4: Describe two earlier CIS 211 labs. Explain the purpose, relevant
    # Python/Streamlit concepts, and what YOU learned. Do not expose grades.
    st.info("Starter Coursework page: add two accurate lab descriptions.")


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")
    # TODO 5: Add attendees, package, room, budget, and show-chart controls.
    # TODO 6: Call calculate_event_cost and budget_balance with current inputs.
    # TODO 7: Show the four cost amounts, remaining budget, and clear status.
    # TODO 8: Use a table and an optional chart of the two actual cost components.
    st.info("Starter Planner page: controls and calculations are not implemented yet.")


# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
