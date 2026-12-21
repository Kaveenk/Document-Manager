# run the file : streamlit run app/main.py
import streamlit as st
import os
import sys

# os.path.dirname(__file__) # app (Give the current folder/directory name of this file(which is main.py))
# os.path.join(os.path.dirname(__file__), '..') # gives the parent directory (Document-Manager)
# base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
# sys.path.append(base_dir)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(BASE_DIR)

from db.database import init_db

st.set_page_config(page_title = 'Document Manager', layout= 'wide') # layout= 'wide' covers the whole page

st.title('📄 Pdf Document Manager')

st.divider()

init_db()

tabs = st.tabs(['Upload', 'Search & View', 'Analytics'])

with tabs[0]:
    # logic for 'Upload'
    pass

with tabs[1]:
    # logic for 'Search & View'
    pass

with tabs[2]:
    # logic for 'Analytics'
    pass