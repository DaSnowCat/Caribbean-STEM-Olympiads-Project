# IMPORTS
import streamlit as st


# Display the title and introduction of the chatbot
st.title("🌱 Farming Chatbot")
st.write("Welcome to Edu-Agro's farming assistant!")
st.write("Ask me a question about climate-resilient farming.")


# List to store the suggested questions for the chatbot
# More questions will be added as more data is collected
questions = [
    "How can I water crops with less waste?",
    "How can I collect rainwater for my crops?",
    "How can I keep my soil moist for longer periods?",
    "Why should I practice crop rotation?",
    "How can I protect crops from strong winds?",
    "Where can I check the forecast for my farm?",
    "Hi, how are you?",
]


# Make a collapsible section to display the suggested questions
with st.expander("Suggested questions"):
    for question in questions:  # for loop to go through each question in the list
        st.write(question)  # display each question from the list


# if statement to check if the chat list does not already exist
if "chat" not in st.session_state:
    # create an empty list to store the conversation history
    # session state prevents the list from resetting when the program reruns
    st.session_state.chat = []


# For loop to go through each message stored in the chat list
for message in st.session_state.chat:
    # access the role key in the dictionary to identify who sent the message
    # create a chat bubble for either the user or the assistant
    with st.chat_message(message["role"]):
        # access the text key in the dictionary to display the message
        st.write(message["text"])

        # if statement to check if the message was sent by the assistant
        if message["role"] == "assistant":
            # if statement to check if the question number is equal to 6
            if message["number"] == 6:
                # display a link to the weather app
                st.page_link(
                    "modules/pages/2_Weather_App.py", label="Open the Weather App"
                )

            # elif statement to check if the question number is between 1 and 5
            elif 1 <= message["number"] <= 5:
                # display a link to the farming education page
                st.page_link(
                    "modules/pages/1_Farming_Education.py",
                    label="Explore farming techniques",
                )


# create a chat input box and store the user's input in the text-box
question = st.chat_input("Hi, I'm Agro! Ask me a farming question...")


# if statement to check if the user entered a question
if question:
    # use the lower() string method to convert the question to lowercase
    # use the strip() string method to remove spaces from the beginning and end
    text = question.lower().strip()

    # use the append() list method to add the user's message to the chat list
    # dictionary to store the role, text and number of the message
    st.session_state.chat.append({"role": "user", "text": question, "number": 0})

    # use if, elif and else statements to determine the chatbot's response
    # the in operator checks if a keyword exists within the user's question
    # the or operator allows more than one keyword to be accepted

    # check if the question is about rainwater harvesting
    if "rainwater" in text or "rain water" in text or "collect rain" in text:
        # assign the value 2 to the number variable
        number = 2

        # string variable to store information about rainwater harvesting
        answer = (
            "Use gutters on a shed or rooftop to direct rainwater into a covered tank. "
            "A screen catches leaves, and a first-flush diverter sends the first runoff away "
            "so less roof dirt enters the tank. Choose a tank based on how much rain your roof "
            "can collect and how much water your crops need, and direct the overflow away from "
            "beds and buildings. In southern St. Elizabeth, vegetable growers used stored roof "
            "water to feed drip lines by gravity during dry periods "
            "(Food and Agriculture Organization of the United Nations, 2019; "
            "Stringer et al., 2017)."
        )

    # check if the question is about mulching or soil moisture
    elif "mulch" in text or "soil moist" in text or "cover crop" in text:
        # assign the value 3 to the number variable
        number = 3

        # string variable to store information about mulching
        answer = (
            "Spread dry leaves, straw, or dried grass over the exposed soil around your crops. "
            "This layer is called mulch. It shades the soil so water evaporates more slowly, "
            "and it softens the impact of heavy rain on the soil surface. Leave a small gap "
            "around plant stems, check the soil beneath the mulch before watering, and add more "
            "where bare patches appear. Farmers in drier parts of Jamaica have used dried "
            "Guinea grass for this purpose "
            "(Food and Agriculture Organization of the United Nations, 2020; Harrison, 2011). "
            "\n\n"
            "You may also consider cover cropping to help conserve soil moisture."
        )

    # check if the question is about crop rotation
    elif "rotation" in text or "rotate crops" in text:
        # assign the value 4 to the number variable
        number = 4

        # string variable to store information about crop rotation
        answer = (
            "Rotate crops by growing a different plant family in the same bed the next season. "
            "For example, follow peppers with beans or maize. Peppers and tomatoes belong to the "
            "same family and can share some pests and diseases, so alternating those two may "
            "leave a host in the bed. A simple way to plan your rotation is to sketch your beds "
            "and write down the crop and season for each one. Use that record when deciding "
            "what to plant next (Gardner, 2022)."
        )

    # check if the question is about windbreaks
    elif "wind" in text or "windbreak" in text:
        # assign the value 5 to the number variable
        number = 5

        # string variable to store information about windbreaks
        answer = (
            "Plant a row of trees or shrubs across the direction your strongest regular winds "
            "usually come from. This windbreak slows the wind and can reduce leaf tearing and "
            "soil loss on the sheltered side. Choose plants suited to your farm and leave enough "
            "space for them to grow without shading crops or competing too much for water. "
            "In Haiti, pea growers used living barriers made from hedges, trees, and tall grasses "
            "to shelter fields and help hold soil in place "
            "(Food and Agriculture Organization of the United Nations, 2019; Wyatt et al., n.d.)."
        )

    # check if the question is about the weather or forecast
    elif "weather" in text or "forecast" in text:
        # assign the value 6 to the number variable
        number = 6

        # string variable to store information about the weather app
        answer = (
            "Open the Weather App, enter the city or town nearest your farm, and select "
            "**Check Weather**. Look at the current conditions and the **Farming Advice for the "
            "Next 3 Days** when it appears. If the forecast shows hot, dry weather, check the "
            "soil near the roots more often and set aside water if your crops need it. If rain "
            "is expected and the soil is still moist, you may be able to delay watering. "
            "Check your field again after the rain before deciding when to irrigate."
        )

    # check if the question is about irrigation or water conservation
    elif (
        "irrigation" in text
        or "drip" in text
        or "water crops" in text
        or "save water" in text
    ):
        # assign the value 1 to the number variable
        number = 1

        # string variable to store information about drip irrigation
        answer = (
            "Try running drip tape along your crop rows so small outlets release water slowly "
            "near the roots. This keeps more of the ground between rows dry, which can reduce "
            "evaporation and weeds. Use a filter to keep sediment from clogging the outlets. "
            "After a trial run, dig a small hole beside a plant to check how far the water spread. "
            "Use what you find to adjust how long you water, and check the soil again before the "
            "next watering (Brouwer et al., 1988). "
            "\n\n"
            "You may also use a plastic bottle filled with water, poke a hole in the cap, "
            "and place the bottle upside down in the soil beside the plant. "
            "This is a low-cost way of practising drip irrigation on a small scale."
        )

    # check if the user is greeting the chatbot
    # the == operator checks if the text is equal to a specific greeting
    elif text == "hi" or text == "hello" or text == "hey" or "how are you" in text:
        # assign the value 7 to the number variable
        number = 7

        # string variable to store the chatbot's greeting
        answer = (
            "Hello! I'm Agro, your very helpful farming assistant! 🌱 "
            "I'm doing great, thanks for asking. "
            "How can I help you with farming today?"
            "Do chatbots have feelings? Well I am great, how may I help you"
            "Thank you so much for asking!:D I am supercalifragilisticexpialidocious! How may I assist you today?"
        )

    # else statement to handle questions that were not recognised
    else:
        # assign the value 0 because no farming topic was recognised
        number = 0

        # string variable to store the default response
        answer = (
            "Sorry, I do not have enough information to answer that question yet. "
            "Try asking me about irrigation, rainwater harvesting, mulching, "
            "crop rotation, windbreaks or weather forecasts."
        )

    # use the append() list method to add the chatbot's response to the chat list
    # dictionary to store the assistant's role, answer and question number
    st.session_state.chat.append(
        {"role": "assistant", "text": answer, "number": number}
    )

    # rerun the program to display the updated conversation
    st.rerun()
