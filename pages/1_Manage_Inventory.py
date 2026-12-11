import streamlit as st

import queries
from db import connect, reset

conn = connect()

st.set_page_config(layout="wide")

st.title("Manage Inventory")

update_item_tab, new_item_tab = st.tabs(["Update an Item", "New Item"])

with update_item_tab:

    item_to_update = st.selectbox(
        "Item to Update",
        options = queries.get_items(conn, 'name'),
        index=None)

    with st.form("add_item_qty"):
         add_qty = st.number_input("Additional Inventory Quantity", placeholder = '0', min_value=0, value = None)

         if st.form_submit_button("Update Item Quantity"):
              # adjusting the quantity .. this used to work and now it doesnt...
              queries.update_item_qty(conn, "name", item_to_update, add_qty)
              new_qty = (queries.get_items_where(conn, 'quantity', item_to_update)).iloc[0]
              st.success(f"Nice! You now have {new_qty} {item_to_update}s")

    with st.form("update_item_name"):
         new_name = st.text_input("New Item Name", placeholder = item_to_update, value = item_to_update)

         if st.form_submit_button("Update Item Name"):
              queries.update_item_name(conn, item_to_update, new_name)
              st.success(f"Nice! {item_to_update} is now {new_name}")


with new_item_tab:

    with st.form("add_inventory_item"):
            name = st.text_input("Item Name")
            size = st.selectbox(
                "Item Size",
                options = queries.get_items(conn, 'size'),
                index=None,
                placeholder="type to add new size or click existing size",
                accept_new_options=True)
            category = st.selectbox(
                "Item Category",
                options = queries.get_items(conn, 'category'),
                index=None,
                placeholder="type to add new category or click existing size",
                accept_new_options=True)
            production_cost = st.number_input("Production Cost", placeholder = '0.00', min_value=0.00, value = None)
            base_price = st.number_input("Base Price of Item", placeholder = '0.00', min_value=0.00, value = None)

            st.text("OR", width="stretch", text_alignment="center")
            col1, col2 = st.columns(2)
            with col1:
                min_price = st.number_input("Minimum Price of Item", placeholder = '0.00', min_value=0.00, value = None)
            with col2:
                max_price = st.number_input("Maximum Price of Item", placeholder = '0.00', min_value=0.00, value = None)

            quantity = st.number_input("Quantity of Item", step = 1, value = 1, min_value=0)


            if st.form_submit_button("Add Item"):
                    queries.add_inventory(conn, name, size, category, production_cost, base_price, min_price, max_price, quantity)
                    st.success(f"Nice! {name} has been added.")
    

st.data_editor(queries.show_inventory(conn).drop(columns=['item_id']), hide_index =True)

if st.button("Reset Inventory"):
    conn.close()
    reset()
    st.rerun()
