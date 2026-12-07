# IMPORTS
import streamlit as st

# Title of the Homepage
edu_agro = "Edu-Agro"
st.title("Edu-Agro")

# Tagline for Edu-Agro
st.write("Building Innovation and Climate Resilience for Agriulture In the Caribbean")


# Welcome message for Edu-Agro
st.header("Welcome to Edu-Agro! ")

# Hook message for Edu-Agro
st.write(
    "\nAre you a small-scale farmer looking to help your crops be at the optimal level?\n"
    "\nOr a student intrested in leanring more about agricultural practices?\n"
    "\nOr even a business looking for fresh local produces?"
)
st.write("Well you've come to the right place!")

# Header for What is Edu-Agro is all about
st.header("What is Edu-Agro?")

#Definition of Edu-Agro
st.write(
    "Edu-Agro is an agricultural education and resource application designed "
    "to empower small-scale Jamaican farmers with the knowledge and tools "
    "needed to adapt to changing climatic conditions. "
    "Climate change poses a significant threat to agriculture in the Caribbean, "
    "particularly through hurricanes, flooding, droughts, and rising temperatures. "
    "These challenges threaten agricultural productivity, food security, "
    "and the livelihoods of farmers. "
    "Edu-Agro promotes climate-resilient farming techniques while providing "
    "practical resources to support informed decision-making, improve agricultural "
    "productivity, and reduce vulnerability to adverse weather conditions. "
    "The application also creates economic opportunities by connecting farmers "
    "with potential buyers through an online agricultural marketplace, "
    "supporting their livelihoods and promoting local agriculture."
)

# Mission for Edu-Agro app
st.header("Our Mission")
st.write(
    "Our mission is to empower Jamaican farmers through education, "
    "technology, and economic opportunities, contributing to a more "
    "sustainable, climate-resilient, and food-secure Jamaica."
)


# BUTTONS

st.header("Check Out What We Offer")

col1, col2, col3 = st.columns(3, border=True)

with col1:
    st.subheader("Farmer Education", text_alignment="justify")
    st.write(
        "Explore climate-resilient farming techniques and learn how they work "
        "and what they can do for your farm."
    )
    education_button = st.button("Farming Techniques")


with col2:
    st.subheader("Weather Application", text_alignment="justify")
    st.write(
        "Access up-to-date weather information to help plan farming activities "
        "and prepare for adverse weather conditions."
    )
    weather_button = st.button("Weather App")

with col3:
    st.subheader("Farming Chatbot", text_alignment="justify")
    st.write("Choose a farming question for a quick answer and a next step.")
    chatbot_button = st.button("Farming Chatbot")


col4, col5, col6 = st.columns(3, border=True)

with col4:
    st.subheader("Farmer Recommendations", text_alignment="justify")
    st.write(
        "Answer five questions about your farming practices and wind exposure "
        "to get recommendations for your farm."
    )
    assessment_button = st.button("Farm Assessment")

with col5:
    st.subheader("Farmer Market", text_alignment="justify")
    st.write("Find local produce, contact a seller, or post crops for sale.")
    buisness_button = st.button("Farmer's Market")

with col6:
    st.subheader("Reference Page", text_alignment="justify")
    st.write(
        "Find the guides and research behind the sustainable and climate-resilient "
        "techniques covered in Farming Education."
    )
    reference_button = st.button("References")


# Condition for when buttons are clicked
if education_button:
    st.switch_page("modules/pages/1_Farming_Education.py")

if weather_button:
    st.switch_page("modules/pages/2_Weather_App.py")

if chatbot_button:
    st.switch_page("modules/pages/3_AI_Chatbot.py")

if assessment_button:
    st.switch_page("modules/pages/4_Farm_Assessment.py")

if buisness_button:
    st.switch_page("modules/pages/5_Farmer_Market.py")

if reference_button:
    st.switch_page("modules/pages/6_References.py")

# Making progress slowly but surely :)
