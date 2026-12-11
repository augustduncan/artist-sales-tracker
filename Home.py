import streamlit as st
import plotly.express as px

import queries
from db import connect, reset

dev = True #toggle, make sure false when pushed
conn = connect(dev)

st.title("Art Sales Tracker")
st.write("Pick a page in the sidebar.")

col1, col2 = st.columns([3,1])

with col2:
    yaxis = st.selectbox(
        "View",
        options = ['Profit', 'Gross Income'])
       
    xaxis = st.selectbox(
        "Based on",
        options = ["Item Name", "Transaction ID", 'Event', 'Day', 'Month'])


    groupby = st.selectbox(
        "Group By",
        options = ["Item Name", "Transaction ID", 'Event', 'Day', 'Month'], index = None)


display_data = queries.profit_table(conn).dropna(subset=[xaxis, yaxis])
display_data['Transaction ID'] = display_data['Transaction ID'].astype(str)


with col1:
    fig = px.bar(
        display_data,
        x = xaxis,
        y = yaxis,
        color = groupby if groupby else None,
        color_discrete_sequence = px.colors.qualitative.Prism
    )


    fig.update_xaxes(categoryorder="category ascending")


    st.plotly_chart(fig)




#item price paid vs average (med of min and max) cost





if dev:
    if st.button("Reset"):
        conn.close()
        reset()
        st.rerun()
