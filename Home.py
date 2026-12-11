import streamlit as st
import plotly.express as px

import queries
from db import connect, reset

dev = True #toggle, make sure false when pushed
conn = connect(dev)

st.set_page_config(layout="wide")

st.title("Art Sales Tracker")
st.write("Pick a page in the sidebar.")

col1, col2 = st.columns([3,1])

with col2:
    yaxis = st.selectbox(
        "View",
        options = ['Profit', 'Gross Income', 'Items Sold'])
       
    xaxis = st.selectbox(
        "Based on",
        options = ["Item Name", "Transaction ID", 'Event', 'Day', 'Month'])


    groupby = st.selectbox(
        "Group By",
        options = ["Item Name", "Transaction ID", 'Event', 'Day', 'Month'], index = None)


display_data = queries.profit_table(conn).dropna(subset=[xaxis, yaxis])
display_data['Transaction ID'] = display_data['Transaction ID'].astype(str)
display_data = display_data.fillna('N/A')


with col1:
    fig = px.bar(
        display_data,
        x = xaxis,
        y = yaxis,
        color = groupby if groupby else None,
        color_discrete_sequence = px.colors.qualitative.Prism
    )

    fig.update_xaxes(categoryorder="category ascending")

    fig.update_layout(
        legend=dict(
            orientation="h",yanchor="top", y=-0.2, xanchor="center", x=0.5)
    )


    st.plotly_chart(fig)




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
