# Name: Syed Zohaib Shah    Roll no: PSEB-2026-010729    Date: 2026-12-11
# Bonus Challenge (+2): Streamlit ticket validator app
import streamlit as st
from pydantic import BaseModel, Field, ValidationError
from typing import Literal


class Ticket(BaseModel):
    category: Literal["billing", "delivery", "other"]
    priority: Literal["low", "medium", "high"]
    summary: str = Field(min_length=1)


st.set_page_config(page_title="Ticket JSON Checker", layout="centered")
st.title("Customer Ticket Reply Checker")
st.write("Paste a raw assistant reply below to validate it against the Ticket schema.")

raw_reply = st.text_area("Assistant reply", height=180, placeholder='{"category": "delivery", "priority": "high", "summary": "..."}')

if st.button("Validate Reply"):
    if not raw_reply.strip():
        st.warning("Please paste a reply first before validating.")
    else:
        try:
            ticket = Ticket.model_validate_json(raw_reply.strip())
            st.success("Valid JSON ticket!")
            col1, col2 = st.columns(2)
            col1.metric("Category", ticket.category)
            col2.metric("Priority", ticket.priority)
            st.markdown(f"**Summary:** {ticket.summary}")
        except ValidationError as err:
            st.error("Invalid reply format. Please ensure it is raw JSON with valid `category` (billing/delivery/other), `priority` (low/medium/high), and non-empty `summary`.")
            with st.expander("Technical validation details"):
                st.code(str(err))
