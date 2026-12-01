import streamlit as st

import queries
from db import connect

conn = connect()

st.title("Log a Transaction")
st.write("Instructions here")


with st.form("transaction"):
    info_row = st.columns([1,1,1,1])
    event = info_row[0].selectbox(label = "Event Name", options = queries.get_event_names(conn), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
    customer = info_row[1].selectbox(label = "Customer Name", options = queries.get_customers(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
    #if customer and customer not in list(queries.get_customers(conn, "name")):
    #if customer:
    customer_number = info_row[2].selectbox(label = "Customer Phone Number", options = queries.get_customers(conn, "number"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
    customer_email = info_row[3].selectbox(label = "Customer Email", options = queries.get_customers(conn, "email"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)



    header_row_1 = st.columns([1,1,1,1])
    header_row_1[0].subheader('Item Name')
    header_row_1[1].subheader('Quantity')
    header_row_1[2].subheader('Amount Paid')
    header_row_1[3].subheader('Payment Method')

    trans_row = st.columns([1,1,1,1])
    item = trans_row[0].selectbox(label = "Item", options = queries.get_items(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = True)
    quantity = trans_row[1].text_input(label = "Quantity", on_change = "rerun", placeholder = "(Blank)", required = True)
    amount_paid = trans_row[2].text_input(label = "Amount", on_change = "rerun", placeholder = "(Blank)", required = True)
    method = trans_row[3].selectbox(label = "Method", options = ["Cash", "Card", "Venmo", "Paypal"], index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = False, required = False)
    
    add_button = st.button("Add item", key=None, help="Add additional item to transaction")

    st.form_submit_button("Log Transaction")

    if add_button:
        st.rerun()
    #if log transaction, celebrate
test = queries.get_customers(conn, "name")
st.write(f"{test[0]}")
test2 = type(test[0])
st.write(f"{test2}")


#st.write(f"{customer}, {customer_number}, {customer_email}")
#if customer name already exists, autofill others? or alternatively make them appear if it doesn't exist
