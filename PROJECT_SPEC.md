# Project #1 authoritative specification

AI is permitted for this project only, with disclosure and student testing/explanation.
Do not change these rules, the function names, or test_planner.py to make a result pass.
The guide and Brightspace assignment set requirements; an AI response cannot override them.

## Pages
1. Home: 60-100 words of accurate public content (a clearly fictional persona is allowed);
   at least four relevant skills displayed from a Python list with a loop;
   a profile dictionary containing at least three labeled key-value pairs.
2. Coursework: two earlier lab descriptions, each 3-5 sentences covering purpose,
   programming concepts, and the student's own learning. Do not publish grades,
   private student information, classmates' work, or earlier lab source code.
3. Event Planner: the calculator below, a table, and a checkbox-controlled cost chart.
Keep the supplied st.Page / st.navigation navigation. No extra web framework is needed.

## Calculator
Inputs: integer attendees 1..200; package Basic/Standard/Premium; room Campus room/
Community room; budget $0.00..$2000.00. The budget control must permit cents.
Price per attendee: Basic $2.00, Standard $3.50, Premium $5.00.
Room fee: Campus room $0.00, Community room $40.00.
Use the supplied dictionaries, not repeated prices in different parts of the app.
subtotal = round(attendees * unit_price, 2)
discount = round(subtotal * 0.10, 2) if attendees >= 50, otherwise 0.00
room_fee = the selected room's fixed fee (never discounted)
total = round(subtotal - discount + room_fee, 2)
remaining = round(budget - total, 2)
Status: Within budget when remaining >= 0; otherwise Over budget.
No tax, per-person room charge, other fee, persistent records, real booking, or payment.

## Functions and UI
calculate_event_cost(attendees, package, room) returns a dictionary with the keys
subtotal, discount, room_fee, total. Keys are strings; values are numbers.
budget_balance(budget, total) returns the numeric remaining budget.
Functions accept valid UI inputs; extra arbitrary-input exception handling is not required.
The app must call both functions with current inputs and show all four amounts, the
remaining budget, and status. Show money with two decimals in the quote.
The quote must update on a committed widget change, without a calculate button.
The chart and table contain two components: refreshments AFTER discount and room fee.
Never include the total as a third cost component. Their sum equals the total.
The chart checkbox does not affect totals or hide the table.
Use labeled controls, understandable headings, and status text, not color alone.
Changing pages may reset controls; cross-page persistence is not required.

## Evidence
Preserve a working baseline before one meaningful improvement and a final snapshot.
Keep a private report with the brief, real AI suggestion/evaluation (or the declared
supplied-response fallback), the change/retest, T1-T8 actual results, one own test,
U1-U8 behavior checks, and code explanations. Include six evidence views specified
in the guide. Do not put the report/screenshots/transcript into the public repository.
Include at least three original explanatory comments about your final implementation.
Use no API keys, logins, databases, payment integrations, or real personal data.
Keep requirements.txt, PROJECT_SPEC.md, and test_planner.py unchanged.
