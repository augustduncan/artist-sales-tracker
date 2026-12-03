import streamlit as st

import queries
from db import connect

conn = connect()

st.title("Log a Transaction")
st.write("Instructions here")


# with st.form("transaction"):
#     info_row = st.columns([1,1,1,1])
#     event = info_row[0].selectbox(label = "Event Name", options = queries.get_event_names(conn), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
#     customer = info_row[1].selectbox(label = "Customer Name", options = queries.get_customers(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
#     #if customer and customer not in list(queries.get_customers(conn, "name")):
#     #if customer:
#     customer_number = info_row[2].selectbox(label = "Customer Phone Number", options = queries.get_customers(conn, "number"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
#     customer_email = info_row[3].selectbox(label = "Customer Email", options = queries.get_customers(conn, "email"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)



#     header_row_1 = st.columns([1,1,1,1])
#     header_row_1[0].subheader('Item Name')
#     header_row_1[1].subheader('Quantity')
#     header_row_1[2].subheader('Amount Paid')
#     header_row_1[3].subheader('Payment Method')

#     trans_row = st.columns([1,1,1,1])
#     item = trans_row[0].selectbox(label = "Item", options = queries.get_items(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = True)
#     quantity = trans_row[1].text_input(label = "Quantity", on_change = "rerun", placeholder = "(Blank)", required = True)
#     amount_paid = trans_row[2].text_input(label = "Amount", on_change = "rerun", placeholder = "(Blank)", required = True)
#     method = trans_row[3].selectbox(label = "Method", options = ["Cash", "Card", "Venmo", "Paypal"], index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = False, required = False)
    
    

#     st.form_submit_button("Log Transaction")



    #if log transaction, celebrate
# test = queries.get_customers(conn, "name")
# st.write(f"{test[0]}")
# test2 = type(test[0])
# st.write(f"{test2}")

# add_button = st.button("Add item", key=None, help="Add additional item to transaction")
# if add_button:
#     st.rerun()
#     print("cool")
#st.write(f"{customer}, {customer_number}, {customer_email}")
#if customer name already exists, autofill others? or alternatively make them appear if it doesn't exist

#reference this in some external doc, rerun at add button? (or lowk javascript might be more straightforward)
num = [1,2,3]
ids = [n+1 for n in range(20)]
d = {}

with st.form("Meow"):

    with st.container(border=True):
        info_row = st.columns([1,1,1,1])
        event = info_row[0].selectbox(label = "Event Name", options = queries.get_event_names(conn), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
        customer = info_row[1].selectbox(label = "Customer Name", options = queries.get_customers(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
        #if customer and customer not in list(queries.get_customers(conn, "name")):
        #if customer:
        customer_number = info_row[2].selectbox(label = "Customer Phone Number", options = queries.get_customers(conn, "number"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)
        customer_email = info_row[3].selectbox(label = "Customer Email", options = queries.get_customers(conn, "email"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False)



    # with st.container():
    #     header_row_1 = st.columns([1,1,1,1])
    #     header_row_1[0].subheader('Item Name')
    #     header_row_1[1].subheader('Quantity')
    #     header_row_1[2].subheader('Amount Paid')
    #     header_row_1[3].subheader('Payment Method')

    #     trans_row = st.columns([1,1,1,1])
    #     item_1 = trans_row[0].selectbox(label = "Item", options = queries.get_items(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = True)
    #     quantity_1 = trans_row[1].text_input(label = "Quantity", on_change = "rerun", placeholder = "(Blank)", required = True)
    #     amount_paid_1 = trans_row[2].text_input(label = "Amount", on_change = "rerun", placeholder = "(Blank)", required = True)
    #     method_1 = trans_row[3].selectbox(label = "Method", options = ["Cash", "Card", "Venmo", "Paypal"], index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = False, required = False)


    # #maybe have these additional elements toggleable with javascript?
    # with st.container():

    #     trans_row = st.columns([1,1,1,1])
    #     item = trans_row[0].selectbox(label = "Item", options = queries.get_items(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = True)
    #     quantity = trans_row[1].text_input(label = "Quantity", on_change = "rerun", placeholder = "(Blank)", required = True)
    #     amount_paid = trans_row[2].text_input(label = "Amount", on_change = "rerun", placeholder = "(Blank)", required = True)
    #     method = trans_row[3].selectbox(label = "Method", options = ["Cash", "Card", "Venmo", "Paypal"], index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = False, required = False)


    # with st.container():

    #     trans_row = st.columns([1,1,1,1])
    #     item = trans_row[0].selectbox(label = "Item", options = queries.get_items(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = True)
    #     quantity = trans_row[1].text_input(label = "Quantity", on_change = "rerun", placeholder = "(Blank)", required = True)
    #     amount_paid = trans_row[2].text_input(label = "Amount", on_change = "rerun", placeholder = "(Blank)", required = True)
    #     method = trans_row[3].selectbox(label = "Method", options = ["Cash", "Card", "Venmo", "Paypal"], index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = False, required = False)

    with st.container(border=True):
        header_row_1 = st.columns([1,1,1,1])
        header_row_1[0].subheader('Item Name')
        header_row_1[1].subheader('Quantity')
        header_row_1[2].subheader('Amount Paid')
        header_row_1[3].subheader('Payment Method')

        for i in num:
            with st.container():
                #thinking about it now making it a dictionary was probably pointless
                trans_row = st.columns([1,1,1,1])
                d["item_" + str(i)] = trans_row[0].selectbox(label = "Item", options = queries.get_items(conn, "name"), index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = True, required = False, key=ids[0])
                d["quantity_" + str(i)] = trans_row[1].text_input(label = "Quantity", on_change = "rerun", placeholder = "(Blank)", required = False, key=ids[1])
                d["amount_paid_" + str(i)] = trans_row[2].text_input(label = "Amount", on_change = "rerun", placeholder = "(Blank)", required = False, key=ids[2])
                d["method_" + str(i)] = trans_row[3].selectbox(label = "Method", options = ["Cash", "Card", "Venmo", "Paypal"], index=None, on_change = "rerun", placeholder = "(Blank)", accept_new_options = False, required = False, key=ids[3])
            del ids[0:4]
    
    if st.form_submit_button():
        # for i in num:
        #     entries = []

        #     if d["item_" + str(i)]:
        #         entries.append(d["item_" + str(i)])
        #     else:
        #         entries.append(None)

        #     if d["quantity_" + str(i)]:
        #         entries.append(d["quantity_" + str(i)])
        #     else:
        #         entries.append(None)

        #     if d["amount_paid_" + str(i)]:
        #         entries.append(d["amount_paid_" + str(i)])
        #     else:
        #         entries.append(None)

        #     if d["method_" + str(i)]:
        #         entries.append(d["method_" + str(i)])
        #     else:
        #         entries.append(None)
        #st.success(f"{d}")
        entries = []
        for i in d:
            if len(i) == 0:
                entries.append(None)
            else:
                entries.append(i)
            
            if len(entries) == 4:
                
                entries = []

        #what tables need to be accessed?
        """
        items
        """
            
            
            
            
            

        #st.success(f'{d}')
        #st.rerun()

# add_button = st.button("Add item", key=None, help="Add additional item to transaction")
# if add_button:
#     st.write("Success")
#     st.rerun()

# submit_button = st.button("Log Transaction", key=None)
# if submit_button:
#     st.success("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
#     st.rerun()