import streamlit as st

import queries
from db import connect

conn = connect()

st.set_page_config(layout="wide")

st.title("Add a Customer")

with st.form("add_customer"):
    name = st.text_input("Name")
    email = st.text_input("Email Address")
    number = st.text_input("Phone Number")
    if st.form_submit_button("Add Customer"):
            queries.add_customer(conn, name, email, number)
            st.success(f"{name} is now in your system.")

st.dataframe(queries.get_customers(conn, ['name', 'email', 'number']), hide_index=True)