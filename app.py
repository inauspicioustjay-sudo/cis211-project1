"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def money(amount):
    """Format a number as dollars for display, e.g. -10 -> "-$10.00"."""
    # Formatting happens only here in the interface. planner.py keeps returning
    # plain numbers so the app can still compare and add them.
    sign = "-" if amount < 0 else ""
    return f"{sign}${abs(amount):,.2f}"


def home_page():
    st.title("Learning Portfolio")
    st.caption("Student demonstration. Public alias only; no private contact details are shown.")

    st.write(
        "I am a student in CIS 211. This portfolio was created to demonstrate what I have "
        "practiced this term. It is intended for my instructor, classmates and anybody who "
        "might be curious on how a beginner such as myself turns Python into a small working "
        "web app, utilizing AI assistance. The Coursework page describes two earlier labs and"
        " what I learned and performed for each one. The Event Planner page is a fictional "
        "campus event budget calculator that shows inputs flowing through functions that I "
        "have tested. I built this with AI assistance and tested the results myself."
    )

    st.subheader("Skills I am building")
    skills = [
        "Writing Python functions that return values",
        "Organizing data with lists and dictionaries",
        "Using if/else decisions and testing boundary cases",
        "Building Streamlit pages with input widgets",
        "Saving work with Git commits and GitHub",
        "Deploying an app to Streamlit Community Cloud",
    ]
    # One loop displays every skill, so adding or editing a list item
    # changes the page without writing another st.write line.
    for skill in skills:
        st.write(f"- {skill}")

    st.subheader("Profile")
    profile = {
        "Public alias": "CIS 211 Student",
        "Course": "CIS 211 - Internet and Emerging Technologies",
        "Current focus": "Python web apps with Streamlit",
        "Interests outside class": "Chess and drawing",
        "Goal": "Explain clearly how an input becomes an output",
    }
    for label, value in profile.items():
        st.write(f"**{label}:** {value}")


def coursework_page():
    st.title("Coursework Showcase")
    st.write("Two earlier CIS 211 labs and what I learned from each. No grades or lab source code are shown.")

    # Each lab is a dictionary so its title and description stay together;
    # the loop below displays every lab the same way.
    labs = [
        {
            "title": "Lab 4: Gotham Chess Club NYC information page",
            "description": (
                "Lab 4 was a one-page Streamlit site for a fictional campus chess club. "
                "I stored the meeting details in a dictionary and the club activities in a list, "
                "and used Markdown for bold and italic text, numbered lists, and a link. "
                "The main concepts were lists, dictionaries, for loops, and the difference between "
                "Markdown formatting and the Python data behind it. What stuck with me was that when "
                "I added a fourth activity to the list, it showed up on the page without any new "
                "display code, because the loop handles every item. I also learned to open the live "
                "link in an incognito window to make sure a normal visitor could actually see it."
            ),
        },
        {
            "title": "Lab 5: Bright Bakery order calculator",
            "description": (
                "Lab 5 was an interactive order calculator for a fictional bakery that turned a "
                "product, a quantity, and a pickup or delivery choice into a live price quote. "
                "I used a menu dictionary for prices, two functions for the discount and shipping "
                "rules, if/else decisions, and Streamlit widgets such as a selectbox, number input, "
                "and checkbox, plus a table and an optional bar chart. The specific thing I learned "
                "was how much one comparison operator matters: using >= instead of > is what lets an "
                "order of exactly $50.00 get the discount. I also learned to keep the quote outside "
                "the button so it updates every time an input changes."
            ),
        },
    ]
    for lab in labs:
        st.subheader(lab["title"])
        st.write(lab["description"])


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")

    st.subheader("Event details")
    # Attendance uses only whole-number arguments and the budget uses only
    # decimal arguments; mixing int and float bounds makes Streamlit raise an error.
    attendees = st.number_input("Attendees", min_value=1, max_value=200, value=20, step=1)
    # The dropdown choices come from the dictionaries in planner.py, so the
    # prices and names are defined in one place only.
    package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room", list(ROOM_FEES.keys()))
    budget = st.number_input(
        "Budget ($)", min_value=0.0, max_value=2000.0, value=100.0, step=0.01, format="%.2f"
    )
    show_chart = st.checkbox("Show cost chart", value=True)

    # No Calculate button: Streamlit reruns this function every time a widget
    # value is committed, so these two calls always use the current inputs.
    result = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, result["total"])

    st.subheader("Estimate")
    col1, col2, col3 = st.columns(3)
    col1.metric("Refreshment subtotal", money(result["subtotal"]))
    col2.metric("Discount", money(result["discount"]))
    col3.metric("Room fee", money(result["room_fee"]))

    col4, col5 = st.columns(2)
    col4.metric("Total estimate", money(result["total"]))
    col5.metric("Remaining budget", money(remaining))

    # The status is written in words (not only a color) and uses >= so that
    # a remaining balance of exactly $0.00 counts as Within budget.
    if remaining >= 0:
        st.success("Status: Within budget")
    else:
        st.error("Status: Over budget")

    # Improvement: walk the visitor through THIS estimate step by step.
    # Every number comes from the same result dictionary shown above, so the
    # explanation can never disagree with the quote.
    with st.expander("How this estimate works"):
        unit_price = REFRESHMENT_PRICES[package]
        st.write(
            f"1. **Refreshments:** {attendees} attendees x {money(unit_price)} per person "
            f"({package}) = {money(result['subtotal'])}."
        )
        if result["discount"] > 0:
            st.write(
                f"2. **Discount:** {attendees} is 50 or more attendees, so refreshments get "
                f"10% off: -{money(result['discount'])}."
            )
        else:
            st.write(
                f"2. **Discount:** the 10% refreshment discount starts at 50 attendees. "
                f"{attendees} is below that, so the discount is $0.00."
            )
        st.write(
            f"3. **Room:** the {room} is a flat {money(result['room_fee'])} for the whole event. "
            "It is never discounted and never charged per person."
        )
        st.write(
            f"4. **Total:** {money(result['subtotal'])} - {money(result['discount'])} + "
            f"{money(result['room_fee'])} = {money(result['total'])}."
        )
        st.write(
            f"5. **Remaining budget:** {money(budget)} - {money(result['total'])} = {money(remaining)}. "
            "Exactly $0.00 remaining means the budget is just enough, so it still counts as Within budget."
        )

    st.subheader("Cost components")
    # Only the two real parts of the total are listed. Adding the total as a
    # third row would double-count it; these two rows already sum to the total.
    components = {
        "Component": ["Refreshments after discount", "Room"],
        "Cost ($)": [round(result["subtotal"] - result["discount"], 2), result["room_fee"]],
    }
    st.dataframe(components, hide_index=True)
    # Only the chart sits inside the checkbox condition, so hiding it never
    # hides the quote or the table.
    if show_chart:
        st.bar_chart(components, x="Component", y="Cost ($)")


# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
