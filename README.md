# Project #1: AI-assisted learning portfolio

A three-page Streamlit app for CIS 211 (Internet and Emerging Technologies).

**Live app:** https://cis211-projec-ovqqtjyjrxru74wk7nea8k.streamlit.app/

## Purpose and audience
A small learning portfolio for my instructor, classmates, and anyone curious how a
beginner turns Python into a working web app. It is published under a public alias.

## Pages
- **Home** - introduction, a skills list displayed with a loop, and a profile dictionary.
- **Coursework** - descriptions of two earlier CIS 211 labs and what I learned from each.
- **Event Planner** - a fictional campus-event budget calculator. It estimates refreshments
  and a room fee, applies a 10% refreshment discount at 50 or more attendees, compares the
  total with a budget, and shows a cost table, an optional chart, and a step-by-step
  "How this estimate works" explanation.

## Run it yourself
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Run the supplied calculation checks:
```sh
python -m unittest -v test_planner.py
```

## Files
- `app.py` - page content, planner controls, and display formatting.
- `planner.py` - fixed sample rates and the two calculation functions (no Streamlit).
- `test_planner.py`, `PROJECT_SPEC.md`, `requirements.txt` - supplied by the course, unchanged.

## Credits and AI assistance
The navigation starter, specification, tests, and sample rates were supplied by the course.
I used an AI coding assistant (Claude) to help write and review the calculation functions,
the planner page, and the explanation expander, and I tested the results myself.
The app does not use AI while it runs and needs no API key or subscription.

## Known limits
- All prices are fictional classroom rates, not real vendor prices.
- This app does **not** book an event, take payment, or save any visitor or customer record.
- Inputs reset when you switch pages; cross-page memory is not included.
- Rounding uses Python's `round`, which is fine for this exercise but is not a production
  accounting system.
