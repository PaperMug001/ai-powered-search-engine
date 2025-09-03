import streamlit as st
import main  # your main.py functions
import sqlite3

st.set_page_config(page_title="AI Search Engine", layout="wide")
st.title("AI-Powered Search Engine")

# Input box
user_query = st.text_input("Ask something:", "")

if st.button("Search") and user_query.strip():
    try:
        with st.spinner("Generating results..."):
            results = main.ask(user_query)
        
        if not results:
            st.warning("No results found.")
        else:
            st.success(f"Found {len(results)} results!")
            
            # Display URLs as clickable links
            for row in results:
                # Assuming first column is URL; adjust if different
                url = row[0]
                st.markdown(f"- [{url}]({url})")
    except sqlite3.Error as e:
        st.error(f"SQL Error: {e}")
    except Exception as e:
        st.error(f"Error: {e}")
