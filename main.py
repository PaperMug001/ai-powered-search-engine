from dotenv import load_dotenv
import os
import db_utils
import ai_query

load_dotenv()

# Example
DB_PATH = 'Chinook_Sqlite.db'
MODEL = 'qwen/qwen3-coder' # better use a light model
OPENROUTER_KEY = os.getenv('OPENROUTER_API_KEY')

def ask(query):
    db_schema = db_utils.get_schema_info(DB_PATH)
    command = ai_query.query(db_schema, MODEL, query, OPENROUTER_KEY)

    # Run the command
    result = db_utils.run_sql(DB_PATH, command, fetch=True)

    return result

print(ask("Show me all album titles and their artists where the genre is Rock."))
