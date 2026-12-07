# IMPORTS
import json  # Reads and writes the market file
import os  # Creates the data folder and replaces the saved file

import streamlit as st  # Displays the menu, forms, and messages


# Function list
# Use read_marketplace() to load saved listings and inquiries
# Use security_code(marketplace_data, code) to find a listing by its seller code
# Use add_record(records, new_record) to number a new record and add it to the list
# Use save_change(action, details) to save a listing, inquiry, or sold status
# Use show_listing(listing) to display the crop, price, weight, and parish
# Use show_inquiry_form(listing) to let a buyer contact the seller
# Use browse_produce() to find available crops and send inquiries
# Use post_produce() to enter and save a new listing
# Use manage_listing() to read inquiries or mark a listing as sold


# These paths start in the project folder where the app runs
marketplace = "data/farmer_market.json"
temporary_file = "data/farmer_market.json.tmp"

# List of the parishes in jamaica
parishes_in_jamaica = [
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


# Functions


def read_marketplace():
    # Reads the saved listings and inquiries
    try:
        with open(marketplace, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"listings": [], "inquiries": []}


def security_code(marketplace_data, code):
    # Finds the listing that matches the seller code
    for listing in marketplace_data["listings"]:
        if listing.get("seller_code") == code:
            return listing
    return None


def add_record(records, new_record):
    # Gives the new record a number and adds it to the list
    new_id = 1
    for record in records:
        if record["id"] >= new_id:
            new_id = record["id"] + 1
    new_record["id"] = new_id
    records.append(new_record)


def save_change(action, details):
    # Saves a new listing or inquiry or marks a listing as sold
    # Mode x creates the temporary file only if it does not exist
    # This stops two people from saving changes at the same time
    try:
        os.makedirs("data", exist_ok=True)
        file = open(temporary_file, "x", encoding="utf-8")
    except FileExistsError:
        st.warning("The market is saving another change. Please try again.")
        return False
    except OSError:
        st.error("The market could not open its save file. Please try again.")
        return False

    saved = False
    try:
        with file:
            # Read the latest data in case someone changed a listing while the form was open
            marketplace_data = read_marketplace()
            if action == "post":
                if security_code(marketplace_data, details["seller_code"]) is not None:
                    st.warning("That seller code is taken. Choose another one.")
                    return False
                add_record(marketplace_data["listings"], details)
            elif action == "inquiry":
                # Use the listing number so crops with the same name stay separate
                matching_listing = None
                for listing in marketplace_data["listings"]:
                    if listing["id"] == details["listing_id"]:
                        matching_listing = listing
                        break

                if matching_listing is None or matching_listing["sold"]:
                    st.warning("This listing is no longer available.")
                    return False
                if (
                    details["pounds"] < 1
                    or details["pounds"] > matching_listing["pounds"]
                ):
                    st.warning("That quantity is unavailable.")
                    return False
                add_record(marketplace_data["inquiries"], details)
            elif action == "sold":
                listing = security_code(marketplace_data, details["code"])
                if listing is None:
                    st.warning("This listing could not be found.")
                    return False
                listing["sold"] = True

            json.dump(marketplace_data, file, indent=2, ensure_ascii=False)

        # Keep the old file until the updated one is ready
        os.replace(temporary_file, marketplace)
        saved = True
    except (OSError, ValueError):
        st.error("The market could not save your change. Please try again.")
        return False
    finally:
        # If the save stops early, remove the temporary file so another save can start
        if not saved:
            os.remove(temporary_file)

    return True


def show_listing(listing):
    # Displays the crop name, price, weight, and parish
    st.subheader(listing["crop"])
    # Divide the price in cents by 100 to show dollars
    price = listing["price_cents"] / 100
    st.text(f"J${price:,.2f} per lb · {listing['pounds']} lb · {listing['parish']}")


def show_inquiry_form(listing):
    # Shows a form buyers can use to contact the seller
    with st.expander("Contact seller"):
        # Use the listing number to give each form its own name
        with st.form(f"inquiry_{listing['id']}"):
            name = st.text_input("Your name", max_chars=80)
            contact = st.text_input("Email or phone", max_chars=100)
            pounds = st.number_input(
                "Pounds wanted",
                min_value=1,
                max_value=listing["pounds"],
                value=None,
                step=1,  # The + and - buttons change the amount by one pound
            )
            st.caption("The seller can see your contact details and reply directly.")
            send = st.form_submit_button("Send inquiry")

        if not send:
            return
        name = name.strip()
        contact = contact.strip()
        if not name or not contact or pounds is None:
            st.warning("Enter your name, contact details, and quantity.")
            return

        inquiry = {
            "listing_id": listing["id"],
            "buyer_name": name,
            "buyer_contact": contact,
            "pounds": pounds,
        }
        if save_change("inquiry", inquiry):
            st.success("Inquiry sent.")


def browse_produce():
    # Shows available crops and lets buyers send an inquiry
    crop_search = st.text_input("Search by crop").strip().lower()
    selected_parish = st.selectbox("Parish", ["All parishes"] + parishes_in_jamaica)
    marketplace_data = read_marketplace()

    # Read listings newest first and skip sold listings or ones outside the search
    found_match = False
    for listing in reversed(marketplace_data["listings"]):
        if listing["sold"] or crop_search not in listing["crop"].lower():
            continue
        if selected_parish != "All parishes" and selected_parish != listing["parish"]:
            continue

        found_match = True
        with st.container(border=True):
            show_listing(listing)
            show_inquiry_form(listing)

    if not found_match:
        if crop_search or selected_parish != "All parishes":
            st.info("No produce matches your search.")
        else:
            st.info("No produce is listed yet.")


def post_produce():
    # Lets a seller enter and save a new listing
    # A form sends all the listing details together when the seller clicks post
    with st.form("post_produce"):
        crop = st.text_input("Crop name", max_chars=60).strip()
        price = st.number_input(
            "Price per pound (J$)",
            min_value=0.01,
            max_value=100000.0,
            value=None,
            step=0.01,  # The + and - buttons change the price by one cent
            format="%.2f",
        )
        # Use step=1 to add or subtract one pound at a time
        pounds = st.number_input("Pounds available", 1, 100000, value=None, step=1)
        parish = st.selectbox("Pickup parish", parishes_in_jamaica, index=None)
        seller_code = st.text_input(
            "Private seller code",
            type="password",
            max_chars=64,
            help="Use at least 8 characters and pick a code that's hard to guess.",
        )
        # The post variable tells us whether the seller clicked the button
        post = st.form_submit_button("Post listing", type="primary")

    if post:
        seller_code = seller_code.strip()
        # Ignore common separators when checking the crop name for letters and numbers
        crop_letters = crop.replace(" ", "").replace("-", "").replace("'", "")
        if (
            not crop
            or price is None
            or pounds is None
            or parish not in parishes_in_jamaica
        ):
            st.warning("Enter the crop, price, quantity, and pickup parish.")
        elif not crop_letters.isalnum():
            st.warning(
                "Use letters, numbers, spaces, hyphens, or apostrophes in the crop name."
            )
        elif not 0.01 <= price <= 100000 or not 1 <= pounds <= 100000:
            st.warning("Enter a valid price and quantity.")
        elif len(seller_code) < 8:
            st.warning("Use at least 8 characters for your seller code.")
        else:
            listing = {
                "crop": crop,
                "price_cents": round(price * 100),
                "pounds": pounds,
                "parish": parish,
                "seller_code": seller_code,
                "sold": False,
            }
            if save_change("post", listing):
                st.success("Listing posted. Keep your seller code to manage it later.")


def manage_listing():
    # Lets a seller read inquiries or mark a listing as sold
    marketplace_data = read_marketplace()
    with st.form("open_listing", clear_on_submit=True):
        entered_code = st.text_input(
            "Private seller code", type="password", max_chars=64
        )
        open_listing = st.form_submit_button("Open listing")

    if open_listing:
        entered_code = entered_code.strip()
        if entered_code and security_code(marketplace_data, entered_code) is not None:
            st.session_state["market_open_code"] = entered_code
        else:
            st.session_state["market_open_code"] = None
            st.warning("No listing matches that code.")

    # Show buyer contact details only after the seller opens their listing
    current_code = st.session_state["market_open_code"]
    listing = None
    if current_code:
        listing = security_code(marketplace_data, current_code)

    if listing is not None:
        show_listing(listing)
        if listing["sold"]:
            st.info("Sold")
        elif st.button("Mark as sold"):
            if save_change("sold", {"code": current_code}):
                st.rerun()

        if st.button("Close listing"):
            st.session_state["market_open_code"] = None
            st.rerun()

        st.subheader("Buyer inquiries")
        found_inquiry = False
        for inquiry in reversed(marketplace_data["inquiries"]):
            if inquiry["listing_id"] == listing["id"]:
                found_inquiry = True
                with st.container(border=True):
                    st.text(f"{inquiry['buyer_name']} · {inquiry['pounds']} lb")
                    st.text(inquiry["buyer_contact"])

        if not found_inquiry:
            st.info("No buyer inquiries yet.")


# Information page
# Remember the code in this browser session after the page runs again
st.session_state.setdefault("market_open_code", None)

st.title("Farmer Market")
menu_option = st.radio(
    "What would you like to do?",
    ["1. Browse produce", "2. Post produce", "3. Manage a listing"],
)
# Use index 0 to get the option number from the start of the label
choice = menu_option[0]

# Call the function for the option the user picked
if choice == "1":
    browse_produce()
elif choice == "2":
    post_produce()
elif choice == "3":
    manage_listing()
