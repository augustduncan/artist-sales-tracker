import streamlit as st

import queries
from db import connect

conn = connect()

st.set_page_config(layout="wide")

st.title("Add an Event")

col1, col2 = st.columns(2)

with col1: 

    with st.form("add_event"):
        name = st.text_input("Event Name")
        location = st.text_input("Location")
        fee = st.text_input("Fee")
        if st.form_submit_button("Add Event"):
                queries.add_event(conn, name, location, fee)
                st.success(f"Nice! See you at {name}.")

with col2:
    st.dataframe(queries.get_event_details(conn), hide_index=True)