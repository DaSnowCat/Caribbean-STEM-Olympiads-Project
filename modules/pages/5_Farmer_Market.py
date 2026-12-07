# IMPORTS
import json  # import json to read and save the market data
import os  # import os to create folders and replace files
import streamlit as st  # import streamlit to create the user interface


# Stores information in the json file
market_file = "data/farmer_market.json"


# list to store the 14 parishes in jamaica
parishes = [
    "Clarendon",
    "Hanover",
    "Kingston",
    "Manchester",
    "Portland",
    "St. Andrew",
    "St. Ann",
    "St. Catherine",
    "St. Elizabeth",
    "St. James",
    "St. Mary",
    "St. Thomas",
    "Trelawny",
    "Westmoreland",
]


# Function 1 - load the saved marketplace data
def load_market():
    # try statement to attempt to open the json file
    try:
        with open(
            market_file, "r", encoding="utf-8"
        ) as file:  # open the json file in read mode (r)
            return json.load(
                file
            )  # convert the json data into a python dictionary and return the dictionary to the main program

    # exception handling if the json file does not exist
    except FileNotFoundError:
        return {
            "listings": [],
            "inquiries": [],
        }  # return a dictionary containing two empty lists

    # exception handling if the file cannot be read
    except (OSError, ValueError):
        st.error(
            "Sorry, the market data could not be loaded."
        )  # display an error message
        st.stop()  # stop the program from running further


# Function 2: Save the marketplace data
def save_market(market):
    # try statement to attempt to save the data
    try:
        os.makedirs(
            "data", exist_ok=True
        )  # create the data folder if it does not already exist
        with open(
            market_file + ".tmp", "w", encoding="utf-8"
        ) as file:  # open a temporary file in write mode (w)
            # convert the python dictionary into json data
            # indent=2 makes the json file easier to read and understand
            json.dump(market, file, indent=2, ensure_ascii=False)

        os.replace(
            market_file + ".tmp", market_file
        )  # replace the old json file with the updated file
        return True  # return true to indicate that the data was saved

    # exception handling if the data cannot be saved
    except OSError:
        st.error("The market data could not be saved.")  # display an error message
        return False  # return false because the data was not saved


# function 3: Find a listing using the seller's private code
def find_listing(listings, code):
    # for loop to go through each dictionary in the listings list
    # this is an example of the use of a linear search
    for listing in listings:
        # if statement to compare the saved code with the entered code
        if listing["seller_code"] == code:
            return listing  # return the dictionary containing the matching listing

    return None  # return none if a matching listing was not found


# function 4: Generate a unique id number for a listing or inquiry
def next_id(records):
    # integer variable to store the next available id number
    number = 1

    # for loop to go through each record in the list
    for record in records:
        # if statement to compare the existing id with the new id
        if record["id"] >= number:
            # add one to the existing id to avoid duplicate ids
            number = record["id"] + 1

    # return the new id number
    return number


# function 5: Display the information about a crop listing
def show_listing(listing):
    # access the crop key in the dictionary to display the crop name
    st.subheader(listing["crop"])

    # float variable to store the price in dollars
    # divide by 100 because the price is stored in cents
    price = listing["price_cents"] / 100

    # f-string to display the price, quantity and parish
    # .2f displays the price to two decimal places
    st.write(
        f"J${price:,.2f} per lb | " f"{listing['pounds']} lb | " f"{listing['parish']}"
    )


# Load the marketplace data

# Call the load_market() function to retrieve the saved data
market = load_market()

# Access the listings list stored in the market dictionary
listings = market["listings"]

# Access the inquiries list stored in the market dictionary
inquiries = market["inquiries"]


# Session state to remember which listing the seller has opened

# if statement to check if the session variable does not already exist
if "market_open_code" not in st.session_state:
    # assign none because no listing has been opened yet
    st.session_state.market_open_code = None


# display the title of the page and introduction
st.title("Farmer's Market")

st.write("Browse fresh produce, post crops for sale or manage your listing.")


# radio buttons to allow the user to select an option
# list to store the three available options
choice = st.radio(
    "What would you like to do?", ["Browse produce", "Post produce", "Manage a listing"]
)


# option 1 - browse produce

# if statement to check if the user selected browse produce
if choice == "Browse produce":
    # text input to allow the buyer to search for a crop
    # strip() removes spaces from the beginning and end
    # lower() converts the text to lowercase
    search = st.text_input("Search by crop").strip().lower()

    # selectbox to allow the buyer to filter crops by parish
    # combine the all parishes list with the list of jamaican parishes
    parish = st.selectbox("Parish", ["All parishes"] + parishes)

    # integer variable to count the number of matching listings
    count = 0

    # for loop to go through each crop listing
    # reversed() displays the newest listings first
    for listing in reversed(listings):
        # if statement to check if the crop has already been sold
        if listing["sold"] == True:
            # continue skips the current listing
            continue

        # check if the searched crop does not match the listing
        if search not in listing["crop"].lower():
            # skip the listing if the crop does not match
            continue

        # check if the listing is outside the selected parish
        if parish != "All parishes" and parish != listing["parish"]:
            # skip the listing if the parish does not match
            continue

        # increase the number of matching listings by one
        count = count + 1

        # create a container with a border for each crop listing
        with st.container(border=True):
            # call the function to display the crop information
            show_listing(listing)

            # expander to allow the buyer to open the contact form
            with st.expander("Contact seller"):
                # create a form to collect the buyer's information
                # f-string to give each form a unique name using the listing id
                with st.form(f"inquiry_{listing['id']}"):
                    # text input to collect the buyer's name
                    name = st.text_input("Your name", max_chars=80)

                    # text input to collect the buyer's contact information
                    contact = st.text_input("Email or phone", max_chars=100)

                    # number input to collect the amount of produce wanted
                    # max_value prevents the buyer from requesting too much
                    pounds = st.number_input(
                        "Pounds wanted",
                        min_value=1,
                        max_value=listing["pounds"],
                        value=None,
                        step=1,
                    )

                    # display information about the buyer's contact details
                    st.caption("The seller can see your contact details.")

                    # boolean variable to check if the button was clicked
                    send = st.form_submit_button("Send inquiry")

                # if statement to check if the buyer submitted the form
                if send:
                    # strip() method to remove unnecessary spaces
                    name = name.strip()
                    contact = contact.strip()

                    # validation to check if any required information is missing
                    if name == "" or contact == "" or pounds is None:
                        # display a warning message
                        st.warning("Enter your name, contact and quantity.")

                    # validation to check if the requested quantity is available
                    elif pounds < 1 or pounds > listing["pounds"]:
                        # display a warning message
                        st.warning("That quantity is unavailable.")

                    # else statement to save the inquiry if the information is valid
                    else:
                        # dictionary to store the buyer's inquiry
                        inquiry = {
                            "id": next_id(inquiries),
                            "listing_id": listing["id"],
                            "buyer_name": name,
                            "buyer_contact": contact,
                            "pounds": pounds,
                        }

                        # append() list method to add the inquiry to the list
                        inquiries.append(inquiry)

                        # call the save_market() function to save the inquiry
                        if save_market(market):
                            # display a success message
                            st.success("Inquiry sent.")

    # if statement to check if no matching crops were found
    if count == 0:
        # display an information message
        st.info("No available produce matches your search.")


# Option 2: post produce

# elif statement to check if the user selected post produce
elif choice == "Post produce":
    # form to collect all the seller's information together
    with st.form("post_produce"):
        # text input to collect the crop name
        crop = st.text_input("Crop name", max_chars=60).strip()

        # number input to collect the price per pound in jamaican dollars
        price = st.number_input(
            "Price per pound (J$)",
            min_value=0.01,
            max_value=100000.0,
            value=None,
            step=0.01,
            format="%.2f",
        )

        # number input to collect the available quantity in pounds
        pounds = st.number_input(
            "Pounds available", min_value=1, max_value=100000, value=None, step=1
        )

        # selectbox to allow the seller to choose a pickup parish
        # index=None prevents a parish from being automatically selected
        parish = st.selectbox("Pickup parish", parishes, index=None)

        # text input to collect the seller's private code
        # type=password hides the characters while they are being entered
        code = st.text_input("Private seller code", type="password", max_chars=30)

        # display instructions for creating a seller code
        st.caption(
            "Use at least 8 characters and use a private seller code that is very hard to guess."
        )

        # boolean variable to check if the seller submitted the form
        post = st.form_submit_button("Post listing")

    # if statement to check if the post button was clicked
    if post:
        # strip() method to remove unnecessary spaces
        code = code.strip()

        # replace() method to temporarily remove spaces, hyphens and apostrophes
        # this allows crop names such as sweet potato
        crop_letters = crop.replace(" ", "").replace("-", "").replace("'", "")

        # validation to check if any required information is missing
        if crop == "" or price is None or pounds is None or parish not in parishes:
            # display a warning message
            st.warning("Enter the crop, price, quantity and parish.")

        # isalnum() method to check for letters and numbers
        elif crop_letters.isalnum() == False:
            # display a warning message
            st.warning(
                "Use letters, numbers, spaces, hyphens or apostrophes in the crop name."
            )

        # validation to check if the price and quantity are within range
        elif price < 0.01 or price > 100000 or pounds < 1 or pounds > 100000:
            # display a warning message
            st.warning("Enter a valid price and quantity.")

        # len() function to check the length of the seller code
        elif len(code) < 8:
            # display a warning message
            st.warning("Your seller code must contain at least 8 characters.")

        # call the find_listing() function to check for duplicate seller codes
        elif find_listing(listings, code) is not None:
            # display a warning message
            st.warning("That seller code is taken. Choose another one.")

        # else statement to create the listing if all the information is valid
        else:
            # dictionary to store the seller's crop information
            listing = {
                "id": next_id(listings),
                "crop": crop,
                "price_cents": round(price * 100),
                "pounds": pounds,
                "parish": parish,
                "seller_code": code,
                "sold": False,
            }

            # the price is multiplied by 100 to convert dollars to cents
            # the round() function converts the result into a whole number
            # false indicates that the crop has not been sold

            # append() list method to add the new listing to the list
            listings.append(listing)

            # call the save_market() function to save the updated data
            if save_market(market):
                # display a success message
                st.success("Listing posted! Keep your seller code to manage it later.")


# option 3: Manage a listing

# elif statement to check if the user selected manage a listing
elif choice == "Manage a listing":
    # form to allow the seller to enter their private code
    # clear_on_submit clears the form after submission
    with st.form("open_listing", clear_on_submit=True):
        # password input to collect the seller's private code
        code = st.text_input("Private seller code", type="password", max_chars=30)

        # boolean variable to check if the button was clicked
        open_listing = st.form_submit_button("Open listing")

    # if statement to check if the seller submitted the form
    if open_listing:
        # call the find_listing() function to search for the seller code
        listing = find_listing(listings, code.strip())

        # if statement to check if the listing was not found
        if listing is None:
            # reset the session variable
            st.session_state.market_open_code = None

            # display a warning message
            st.warning("No listing matches that code.")

        # else statement if the listing was found
        else:
            # session state to remember the seller code when the page reruns
            st.session_state.market_open_code = code.strip()

    # call the function to retrieve the seller's opened listing
    listing = find_listing(listings, st.session_state.market_open_code)

    # if statement to check if a matching listing exists
    if listing is not None:
        # call the function to display the crop information
        show_listing(listing)

        # if statement to check if the crop has already been sold
        if listing["sold"] == True:
            # display the sold status
            st.info("Sold")

        # elif statement to check if the mark as sold button was clicked
        elif st.button("Mark as sold"):
            # update the boolean value in the listing dictionary
            listing["sold"] = True

            # call the function to save the updated listing
            if save_market(market):
                # rerun the page to display the updated status
                st.rerun()

        # if statement to check if the close listing button was clicked
        if st.button("Close listing"):
            # reset the seller code stored in session state
            st.session_state.market_open_code = None

            # rerun the page to hide the listing
            st.rerun()

        # display the heading for the buyer inquiries
        st.subheader("Buyer inquiries")

        # integer variable to count the number of inquiries
        count = 0

        # for loop to go through each inquiry in the list
        # reversed() displays the newest inquiries first
        for inquiry in reversed(inquiries):
            # compare the listing ids to find inquiries for this specific crop
            if inquiry["listing_id"] == listing["id"]:
                # increase the number of matching inquiries by one
                count = count + 1

                # create a container for each buyer inquiry
                with st.container(border=True):
                    # f-string to display the buyer's name and quantity wanted
                    st.text(f"{inquiry['buyer_name']} | {inquiry['pounds']} lb")

                    # access the buyer_contact key to display the contact details
                    st.text(inquiry["buyer_contact"])

        # if statement to check if there are no inquiries
        if count == 0:
            # display an information message
            st.info("No buyer inquiries yet.")

# More updates are coming to the farmer's market very soon!
