import streamlit as st

import queries
from db import connect
import datetime
import os
import random

conn = connect()

st.set_page_config(layout="wide")

st.title("Log a Transaction")
st.write("Log items sold in a transaction, as well as additional information. Time is recorded automatically.")


store = open("pages/item_row_number.txt", 'r+')
store_num = int(store.read())
store.close()

#used to create for loop that allows for add/remove item button. unique ids needed for each column in add row.
num = [n for n in range(1,store_num+1)]
ids = [n+1 for n in range(20)]
d = {}


with st.form("Meow"):

    with st.container(border=True):
        info_row = st.columns([1,1,1,1,1])
        event = info_row[0].selectbox(label = "Event Name", options = queries.get_event_names(conn), index=None, on_change = "rerun", placeholder = "", accept_new_options = False, required = False, help = "Add new events from Add event page.")
        customer = info_row[1].selectbox(label = "Customer Name", options = queries.get_customers(conn, "name"), index=None, on_change = "rerun", placeholder = "", accept_new_options = True, required = False, help = "Customer info optional. Can be added from here.")
        customer_number = info_row[2].selectbox(label = "Customer Phone Number", options = queries.get_customers(conn, "number"), index=None, on_change = "rerun", placeholder = "", accept_new_options = True, required = False)
        customer_email = info_row[3].selectbox(label = "Customer Email", options = queries.get_customers(conn, "email"), index=None, on_change = "rerun", placeholder = "", accept_new_options = True, required = False)
        note = info_row[4].text_input(label = "Note", on_change = "rerun", placeholder = "....", required = False)


    with st.container(border=True):
        header_row_1 = st.columns([1,1,1,1])
        header_row_1[0].subheader('Item Name')
        header_row_1[1].subheader('Quantity')
        header_row_1[2].subheader('Amount Paid')
        header_row_1[3].subheader('Payment Method')

        for i in num:
            with st.container():
                trans_row = st.columns([1,1,1,1])
                d["item_" + str(i)] = trans_row[0].selectbox(label = "Item", options = queries.get_items(conn, "name"), index=None, on_change = "rerun", placeholder = "", accept_new_options = False, required = True, key=ids[0], help = "Go to Manage Inventory page to add new items.")
                d["quantity_" + str(i)] = trans_row[1].text_input(label = "Quantity", on_change = "rerun", placeholder = "1", required = True, key=ids[1])
                d["amount_paid_" + str(i)] = trans_row[2].text_input(label = "Amount", on_change = "rerun", placeholder = "0.00", required = True, key=ids[2])
                d["method_" + str(i)] = trans_row[3].selectbox(label = "Method", options = ["Cash", "Card", "Venmo", "Paypal"], index=None, on_change = "rerun", placeholder = "", accept_new_options = False, required = False, key=ids[3])
            del ids[0:4]
    
    if st.form_submit_button():
        if not event:
            #event = None #idea: have none (and maybe online or something) as a default value in event table, can reference here as a default
            pass
        else:
            event = queries.convert_name_id(conn, 'event_id', 'event', 'name', event)
        
        if not customer:
            pass
        elif len(customer) > 0:
            #if customer isn't already in db, add them
            if customer not in list(queries.get_customers(conn, 'name')):
                queries.add_customer(conn, customer, customer_email, customer_number)

            customer = queries.convert_name_id(conn, 'customer_id', 'customer', 'name', customer)
        else:
            pass

        if not note:
            note = None

        time = datetime.datetime.now()

        transaction_id = int(queries.add_transaction(conn, event, customer, time, note))



        entries = []
        for i in d:
            
            entries.append(d[i])
            
            if len(entries) >= 4:

                #convert item name to id
                entries[0] = queries.convert_name_id(conn, 'item_id', 'inventory', 'name', entries[0])
                
                item_id, quantity, amount_paid, method = entries
                queries.add_sale(conn, transaction_id, item_id, quantity, amount_paid, method)
                entries = []

                quantity = -int(quantity)
                queries.update_item_qty(conn, "item_id", item_id, quantity) 

        

        img_num = random.choice([1,2,3,4])
        st.image(os.getcwd() + f"/media/{str(img_num)}.jpg", width=250)
        st.audio(os.getcwd() + "/media/good_job.mp3", start_time=1, end_time=4, autoplay=True)
        st.success("Success!")



button_row = st.columns([1,1,1])
add_button = button_row[0].button("Add item", key=None, help="Add additional item to transaction") #align buttons
remove_button = button_row[2].button("Remove item", key=None, help="Remove item from transaction")


if add_button:
    store = open("pages/item_row_number.txt", 'r+')
    store_num = int(store.read())
    store.close()

    store = open("pages/item_row_number.txt", 'w+')
    store.write(str(store_num+1))
    store.close()

    st.success("Item Added")
    st.rerun()

if remove_button:
    store = open("pages/item_row_number.txt", 'r+')
    store_num = int(store.read())
    store.close()

    if store_num > 1:

        store = open("pages/item_row_number.txt", 'w+')
        store.write(str(store_num-1))
        store.close()

        st.success("Item Added")
        st.rerun()
    else:
        st.write("Cannot have 0 items")