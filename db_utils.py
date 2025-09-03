import sqlite3

# Run SQL command helper
def run_sql(db_path, sql, params=None, fetch=False):
    """
    Opens a new connection, runs SQL, closes connection.
    
    Args:
        db_path (str): path to SQLite database
        sql (str): SQL query string
        params (tuple/list): parameters for query
        fetch (bool): return rows if True
    
    Returns:
        list of tuples if fetch=True, else None
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    result = None
    try:
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        
        if fetch:
            result = cursor.fetchall()
        
        conn.commit()
    except sqlite3.Error as e:
        return e
    finally:
        conn.close()
    
    return result

# Schema inspection helper (excluding 'content' column)
def get_schema_info(db_path):
    schema = {}
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [t[0] for t in cursor.fetchall()]
    
    for table in tables:
        cursor.execute(f"PRAGMA table_info({table});")
        columns = [col[1] for col in cursor.fetchall() if col[1] != "content"]  # Exclude 'content'
        
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        row_count = cursor.fetchone()[0]
        
        schema[table] = {"columns": columns, "row_count": row_count}
    
    conn.close()
    return schema
    