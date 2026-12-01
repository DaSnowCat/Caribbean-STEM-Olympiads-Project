# IMPORTS
import streamlit as st

# Page configuration that sets the page title and icon for the tab of the page. ALso sets the layout of how the page is displayed.

st.set_page_config(page_title="Edu-Agro", page_icon="🍀", layout="wide")

# List of pages in the web-app to navigate
pages = [
    st.Page("modules/pages/0_Homepage.py", title="Edu-Agro"),
    st.Page("modules/pages/1_Farming_Education.py", title="Farming Education"),
    st.Page("modules/pages/2_Weather_App.py", title="Weather App"),
    st.Page("modules/pages/3_AI_Chatbot.py", title="AI Chatbot"),
    st.Page("modules/pages/4_Farm_Assessment.py", title="Farm Assessment"),
    st.Page("modules/pages/5_Farmer_Market.py", title="Farmer Market"),
    st.Page("modules/pages/6_References.py", title="References"),
]
pg = st.navigation(
    pages, position="sidebar"
)  # This put the pages at the top for navigation rather than to the side. To have a sidebar navigation, change position to "sidebar" (Has colors for the sidebar).
pg.run()  # This is used to run and display the page
