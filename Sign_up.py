
import json
import streamlit as st

users = {}

def update_users():
    with open("user_data.json", 'w') as f:
        json.dump(users, f)


def signup(username, displayname, password, email, age, address):
    if username in users:
        st.info("Please enter a unique username.")
        return

    users[username] = {
        "username": username,
        "displayname": displayname,
        "password": password,
        "email": email,
        "age": age,
        "address": address
    }

    update_users()
    st.success("Account created successfully!")


def load_data():
    global users

    try:
        with open("user_data.json", 'r') as f:
            users = json.load(f)

    except FileNotFoundError:
        users = {}


load_data()

st.write("# Sign Up")

input_username = st.text_input("Username: ")
input_displayname = st.text_input("Display name: ")
input_age = st.number_input("Age:", min_value=0, step=1)
input_address = st.text_input("Address: ")
input_email = st.text_input("Email: ")
input_password = st.text_input("Password: ", type="password")

clicked = st.button("Sign UP!")

if clicked:

    validated = 0

    # Username
    username = input_username.strip()

    if username == "":
        st.warning("Please enter an actual username.")
    else:
        validated += 1

    # Password
    password = input_password.strip()

    if password == "":
        st.warning("Please enter an actual password.")
    else:
        validated += 1

    # Email
    email = input_email.strip()

    if email == "":
        st.warning("Please enter an actual email address.")
    else:
        validated += 1

    # Address
    address = input_address.strip()

    if address == "":
        st.warning("Please enter an actual address.")
    else:
        validated += 1

    # Age
    age = input_age

    if age <= 0:
        st.warning("Please enter a valid age.")
    else:
        validated += 1

    # Display name
    displayname = input_displayname.strip()

    if displayname == "":
        st.warning("Please enter an actual display name.")
    else:
        validated += 1

    # Signup
    if validated == 6:
        signup(username, displayname, password, email, age, address)
