import sqlite3
import pandas as pd

#-------------------------------read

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
    return pd.read_sql_query("""select name as item_name, sale_id, amount_paid - production_cost as profit, t.*, amount_paid as gross_income,
        strftime('%Y-%m-%d', datetime) as day, strftime('%Y-%m', datetime) as month
        from inventory i 
        left join sale s on s.item_id = i.item_id
        left join transactions t on t.transaction_id = s.transaction_id
    """, conn)

def get_items_sold(conn, col=False):
    #returns name, _count, _sum, size, category
    query = """
    with cte_count AS (
        SELECT i.name, SUM(s.quantity) AS _count, SUM(s.amount_paid) AS _sum
        FROM inventory as i
        JOIN sale as s
        ON i.item_id = s.item_id
        GROUP BY 1)

        SELECT cc.*, i.size, i.category
        FROM cte_count AS cc
        JOIN inventory as i
        ON i.name = cc.name
    """
    r = pd.read_sql_query(query, conn)

    if col:
        return r[col]
    else:
        return r


#function for amount made over ___?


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

def update_item_qty(conn, name, add_qty):
    conn.execute(
        "UPDATE inventory SET quantity = (quantity + ?) WHERE name = ?", (add_qty, name)
    )
    conn.commit()
