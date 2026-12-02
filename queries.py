import sqlite3
import pandas as pd

# read

def products(conn):
    return pd.read_sql_query("SELECT name FROM inventory ORDER BY name", conn)["name"]

def show_inventory(conn):
    return pd.read_sql_query("SELECT * FROM inventory", conn)

'''
def orphan_count(conn):
     return pd.read_sql_query(
        "SELECT COUNT(*) AS n FROM bed_log WHERE bed_id NOT IN (SELECT bed_id FROM bed)",
         conn,
     )["n"][0]

#would it make sense for us to have something like this? Every table feels pretty independent from eachother. Even transactions referencing an item no longer sold shouldn't be an issue due to foreign key restraint.

# hmmm im not sure. my initial thought is no, but i can imagine wanting to kind of seperate items not sold anymore.
# i think we come back to it once we have some functionality and see if it makes sense
'''

def get_customers(conn, col):
    return pd.read_sql_query("SELECT * FROM customer", conn)[col]

def get_customer_details(conn):
    return pd.read_sql_query("SELECT name, email, number FROM customer", conn)

def get_event_names(conn):
    return pd.read_sql_query("SELECT name FROM event", conn)

def get_event_details(conn):
    return pd.read_sql_query("SELECT name, location, fee FROM event", conn)

def get_items(conn, col):
    return pd.read_sql_query("SELECT * FROM inventory", conn)[col]

def get_items(conn, col):
    return pd.read_sql_query("SELECT * FROM inventory", conn)[col]

# write

def add_event(conn, name, location, fee):
    conn.execute(
        "INSERT INTO event (name, location, fee) VALUES (?, ?, ?)",
        (name, location, fee),
    )
    conn.commit()

def add_customer(conn, name, email, number):
    conn.execute(
        "INSERT INTO customer (name, email, number) VALUES (?, ?, ?)",
        (name, email, number),
    )
    conn.commit()
