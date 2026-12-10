import streamlit as st

import queries
from db import connect, reset

dev = True #toggle, make sure false when pushed
conn = connect(dev)

st.title("Art Sales Tracker")
st.write("Pick a page in the sidebar.")


if dev:
    if st.button("Reset"):
        conn.close()
        reset()
        st.rerun()
