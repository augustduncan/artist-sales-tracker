import streamlit as st
import plotly.express as px

import queries
from db import connect, reset

dev = True #toggle, make sure false when pushed
conn = connect(dev)

# st.title("Art Sales Tracker")
# st.write("Pick a page in the sidebar.")

# xaxis = "item_name"
# yaxis = "profit"

# col1, col2 = st.columns([3,1])

# with col2:
#     yaxis = st.selectbox(
#         "Y Axis",
#         options = ['profit', 'gross_income'],
#         index = None)
        
#     xaxis = st.selectbox(
#         "X Axis",
#         options = ["item_name", "transaction_id", 'event_id', 'day', 'month'],
#         index = None)


# with col1: 
#     fig = px.bar(
#         queries.profit_table(conn).dropna(subset=[xaxis, yaxis]),
#         x = xaxis,
#         y = yaxis,
#         text_auto=True 
#     )

#     st.plotly_chart(fig, use_container_width=True)




#     # st.bar_chart(queries.profit_table(conn).dropna(subset=[xaxis, yaxis]), x = xaxis, y = yaxis)



#item price paid vs average (med of min and max) cost
with st.container():
    tab = values=queries.get_items_sold(conn)
    #need to improve function to order by diff things
    fig_quantity = px.pie(tab, tab['_count'], names=tab['name'], title='Items sold by name')

    st.plotly_chart(fig_name)

    # st.write(tab)
    # st.write(tab[0])
    # st.write(tab['name'])




if dev:
    if st.button("Reset"):
        conn.close()
        reset()
        st.rerun()
