from dotenv import load_dotenv
import os
import db_utils
import ai_query
import sqlite3

#
load_dotenv()

# Example
DB_PATH = 'Chinook_Sqlite.db'
MODEL = 'meta-llama/llama-3.3-8b-instruct:free' # better use a light model
OPENROUTER_KEY = os.getenv('OPENROUTER_API_KEY')

# with error handling
def ask(query, max_attempts=3):
    db_schema = db_utils.get_schema_info(DB_PATH)
    attempt = 0
    last_error = None
    command_query = query

    while attempt < max_attempts:
        command = ai_query.query(db_schema, MODEL, command_query, OPENROUTER_KEY)
        result = db_utils.run_sql(DB_PATH, command, fetch=True)
        
        if not isinstance(result, sqlite3.Error):
            return result  # Success!
        
        # If there was an error, prepare for next attempt
        last_error = result
        command_query = query + ' fix this, and give correct command'
        attempt += 1
        print(attempt)

    # If we reach here, all attempts failed
    raise last_error

# Example
print(ask("Show me all album titles and their artists where the genre is Rock."))