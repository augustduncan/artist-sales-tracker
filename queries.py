import sqlite3
import pandas as pd

#-------------------------------read

def products(conn):
    return pd.read_sql_query("SELECT name FROM inventory ORDER BY name", conn)["name"]

def show_inventory(conn):
    return pd.read_sql_query("SELECT * FROM inventory", conn)

def get_customers(conn, col):
    return pd.read_sql_query("SELECT * FROM customer", conn)[col]

def get_event_names(conn):
    return pd.read_sql_query("SELECT name FROM event", conn)

def get_event_details(conn):
    return pd.read_sql_query("SELECT name, location, fee FROM event", conn)

def get_items(conn, col):
    return pd.read_sql_query("SELECT * FROM inventory", conn)[col]

def get_items_where(conn, col, name):
    return pd.read_sql_query("SELECT * FROM inventory WHERE name = :name", conn, params={"name" : name})[col]

def convert_name_id(conn, _id, table, name, search):
    #formatting variables absolutely SHOULD NEVER have user input. the only one users could control is the name searched
    query = "SELECT "+_id+" AS meow FROM "+table+" WHERE "+name+" = ?"
    return int(pd.read_sql_query(query, conn, params=(search,)).at[0, 'meow']) #returns a single number

def profit_table(conn):
    return pd.read_sql_query("""SELECT i.name AS 'Item Name', sale_id AS 'Sale ID', amount_paid - production_cost AS Profit,
        t.transaction_id AS 'Transaction ID', e.name AS 'Event', amount_paid AS 'Gross Income',
        STRFTIME('%Y-%m-%d', datetime) as Day, STRFTIME('%Y-%m', datetime) as Month, s.quantity as 'Items Sold'
        FROM inventory i
        LEFT JOIN sale s ON s.item_id = i.item_id
        LEFT JOIN transactions t ON t.transaction_id = s.transaction_id
        LEFT JOIN event e ON t.event_id = e.event_id
    """, conn)

def profit_table_group(conn, groupby):
    return pd.read_sql_query("""SELECT i.name AS 'Item Name', amount_paid - production_cost AS Profit,
        t.transaction_id AS 'Transaction ID', e.name AS 'Event', amount_paid AS 'Gross Income',
        STRFTIME('%Y-%m-%d', datetime) as Day, STRFTIME('%Y-%m', datetime) as Month, , sum(s.quantity) as 'Items Sold'
        FROM inventory i
        LEFT JOIN sale s ON s.item_id = i.item_id
        LEFT JOIN transactions t ON t.transaction_id = s.transaction_id
        LEFT JOIN event e ON t.event_id = e.event_id
        GROUP BY :groupby """, conn, params={"groupby" : groupby})


def get_items_sold(conn, gb="name"):
    #never allow user input into this function for fear of injection
    
    #group by = name, category, size
    #col = name, _count, _sum, size, or category

    cols = ["name", "size", "category"]
    if gb in cols:
        cols.remove(gb)
    else:
        return

    query = """
    with cte_count AS (
        SELECT i."""+gb+""", SUM(s.quantity) AS _count, SUM(s.amount_paid) AS _sum
        FROM inventory as i
        JOIN sale as s
        ON i.item_id = s.item_id
        GROUP BY 1)

        SELECT cc.*, i."""+cols[0]+""", i."""+cols[1]+"""
        FROM cte_count AS cc
        JOIN inventory as i
        ON i."""+gb+""" = cc."""+gb

    return pd.read_sql_query(query, conn)
    



#----------------------------------write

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

def add_transaction(conn, event_id, customer_id, datetime, note):
    #adds transaction and returns id it just added
    conn.execute(
        "INSERT INTO transactions (event_id, customer_id, datetime, note) VALUES (?, ?, ?, ?)",
        (event_id, customer_id, datetime, note,),
    )
    conn.commit()

    return pd.read_sql_query("SELECT MAX(transaction_id) AS meow FROM transactions", conn).at[0, 'meow']

def add_sale(conn, transaction_id, item_id, quantity, amount_paid, method):
    conn.execute(
        "INSERT INTO sale (transaction_id, item_id, quantity, amount_paid, method) VALUES (?, ?, ?, ?, ?)",
        (transaction_id, item_id, quantity, amount_paid, method),
    )
    conn.commit()

def add_inventory(conn, name, size, category, production_cost, base_price, min_price, max_price, quantity):
    conn.execute(
        "INSERT INTO inventory (name, size, category, production_cost, base_price, min_price, max_price, quantity) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (name, size, category, production_cost, base_price, min_price, max_price, quantity),
    )
    conn.commit()

def update_item_name(conn, name, new_value):
    conn.execute(
        "UPDATE inventory SET name = ? WHERE name = ?", (new_value, name)
    )
    conn.commit()

def update_item_qty(conn, wherevar, name, add_qty):
    #add_qty and name will be controlled by user. wherevar should not be.
    conn.execute(
        "UPDATE inventory SET quantity = (quantity + ?) WHERE "+wherevar+" = ?", (add_qty, name)
    )
    conn.commit()
