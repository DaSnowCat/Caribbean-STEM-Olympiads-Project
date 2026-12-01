# IMPORTS
import streamlit as st


st.title("Farming Chatbot")
st.write("Choose one of the six questions for a quick farming tip.")

# Sample questions for the chatbot (more are coming soon).
questions = [
    "1. How can I water crops with less waste?",
    "2. How can I collect rainwater for my crops?",
    "3. How can I keep my soil moist for longer periods?",
    "4. Why should I practice crop rotation?",
    "5. How can I protect crops from strong winds?",
    "6. Where can I check the forecast for my farm?",
]

# For loop to display the questions
for question in questions:
    st.write(question)

question_number = (
    st.radio(
        "Choose a question number",
        [1, 2, 3, 4, 5, 6],
        index=None,  # start the options with no automatic selections
        horizontal=True,  # arrange options horizontally
    )
    or 0
)

if question_number == 1:
    answer = (
        "Try running drip tape along your crop rows so small outlets release water slowly "
        "near the roots. This keeps more of the ground between rows dry, which can reduce "
        "evaporation and weeds. Use a filter to keep sediment from clogging the outlets. "
        "After a trial run, dig a small hole beside a plant to check how far the water spread. "
        "Use what you find to adjust how long you water, and check the soil again before the "
        "next watering (Brouwer et al., 1988)."
        "You may also use plastic bottle filled with water and poke a hole at the cap to "
        "and place the plastic bottle inverted in the soil beside the plant."
        "This is a cost effective wya of practicing drip irrigation."
    )
elif question_number == 2:
    answer = (
        "Use gutters on a shed or rooftops to direct rainwater into a covered tank. "
        "A screen catches leaves, and a first-flush diverter sends the first runoff away "
        "so less roof dirt enters the tank. Choose a tank based on how much rain your roof "
        "can collect and how much water your crops need, and direct the overflow away from "
        "beds and buildings. In southern St. Elizabeth, vegetable growers used stored roof "
        "water to feed drip lines by gravity during dry periods (Food and Agriculture "
        "Organization of the United Nations, 2019; Stringer et al., 2017)."
    )
elif question_number == 3:
    answer = (
        "Spread dry leaves, straw, or dried grass over the exposed soil around your crops. "
        "This layer is called mulch. It shades the soil so water evaporates more slowly, "
        "and it softens the impact of heavy rain on the soil surface. Leave a small gap "
        "around plant stems, check the soil beneath the mulch before watering, and add more "
        "where bare patches appear. Farmers in drier parts of Jamaica have used dried "
        "Guinea grass for this purpose (Food and Agriculture Organization of the United Nations, "
        "2020; Harrison, 2011)."
        "You may also practice cover-cropping to keep the soil moist."
    )
elif question_number == 4:
    answer = (
        "Rotate crops by growing a different plant family in the same bed the next season. "
        "For example, follow peppers with beans or maize. Peppers and tomatoes belong to the "
        "same family and can share some pests and diseases, so alternating those two may "
        "leave a host in the bed. A simple way to plan your rotation is to sketch your beds "
        "and write down the crop and season for each one. Use that record when deciding "
        "what to plant next (Gardner, 2022)."
    )
elif question_number == 5:
    answer = (
        "Plant a row of trees or shrubs across the direction your strongest regular winds "
        "usually come from. This windbreak slows the wind and can reduce leaf tearing and "
        "soil loss on the sheltered side. Choose plants suited to your farm and leave enough "
        "space for them to grow without shading crops or competing too much for water. "
        "In Haiti, pea growers used living barriers made from hedges, trees, and tall grasses "
        "to shelter fields and help hold soil in place (Food and Agriculture Organization of "
        "the United Nations, 2019; Wyatt et al., n.d.)."
    )
elif question_number == 6:
    answer = (
        "Open the Weather App, enter the city or town nearest your farm, and select "
        "**Check Weather**. Look at the current conditions and the **Farming Advice for the "
        "Next 3 Days** when it appears. If the forecast shows hot, dry weather, check the "
        "soil near the roots more often and set aside water if your crops need it. If rain "
        "is expected and the soil is still moist, you may be able to delay watering. "
        "Check your field again after the rain before deciding when to irrigate."
    )
else:
    answer = 0


# Show the chat only after the user picks a question
if question_number != 0:
    with st.chat_message("user"):
        # Subtract 1 because the list starts at index 0
        st.write(questions[question_number - 1])

    with st.chat_message("assistant"):
        # Show the answer in the chatbot message
        st.write(answer)
        # Link question 6 to the weather app and the other questions to farming education
        if question_number == 6:
            st.page_link("modules/pages/2_Weather_App.py", label="Open the Weather App")
        else:
            st.page_link(
                "modules/pages/1_Farming_Education.py",
                label="Explore farming techniques",
            )
