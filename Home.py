import streamlit as st
import random
import plotly.express as px

import queries
from db import connect, reset

dev = True #toggle, make sure false when pushed
conn = connect(dev)

st.set_page_config(layout="wide")

st.title("Art Sales Tracker")
st.write("Pick a page in the sidebar, or view your stats below.")

palette = list(px.colors.qualitative.Antique)
random.seed(25)
random.shuffle(palette)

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
        color_discrete_sequence = palette
    )

    fig.update_xaxes(categoryorder="category ascending")

    fig.update_layout(
        legend=dict(
            orientation="h",yanchor="top", y=-0.2, xanchor="center", x=0.5)
    )


    st.plotly_chart(fig)




#item price paid vs average (med of min and max) cost
with st.container():

    random.shuffle(palette)
    tab = queries.get_items_sold(conn, 'name')
    fig_name = px.pie(tab, values=tab['_count'], names=tab['name'], title='Items sold by name', color_discrete_sequence=palette) #magma
    fig_name.update_layout(showlegend=False)

    random.shuffle(palette)
    tab2 = queries.get_items_sold(conn, 'size')
    fig_size = px.pie(tab2, values=tab2['_count'], names=tab2['size'], title='Items sold by size', color_discrete_sequence=palette) #ice_r
    fig_size.update_layout(showlegend=False)

    random.shuffle(palette)
    tab3 = queries.get_items_sold(conn, 'category')
    fig_category = px.pie(tab3, values=tab3['_count'], names=tab3['category'], title='Items sold by category', color_discrete_sequence=palette) # rainbow
    fig_category.update_layout(showlegend=False)

    pie_col = st.columns([1,1,1])

    with pie_col[0]:
        st.plotly_chart(fig_name, use_container_width=True)
    with pie_col[1]:
        st.plotly_chart(fig_size, use_container_width=True)
    with pie_col[2]:
        st.plotly_chart(fig_category, use_container_width=True)




if dev:
    if st.button("Reset"):
        conn.close()
        reset()
        st.rerun()
