# IMPORTS
import streamlit as st

st.title("🌾 Farming Education!")
st.write("Learn how farming techniques can help protect crops, soil, and water.")
st.page_link("modules/pages/6_References.py", label="View the APA references")

# Give each technique a number for the match below
technique_names = {
    1: "Drip Irrigation",
    2: "Rainwater Harvesting",
    3: "Mulching",
    4: "Cover Cropping",
    5: "Crop Rotation",
    6: "Agroforestry and Windbreaks",
    7: "Hurricane-Resistant Greenhouses",
    8: "Solar-Powered Irrigation Systems",
    9: "Contour Cropping",
}


def drip_irrigation():
    # Returns the details for drip irrigation
    return {
        "question": "What is drip irrigation?",
        "definition": (
            "Drip irrigation involves “dripping water onto the soil at very low rates” (Brouwer et al., "
            "1988, Section 6.1, para. 1)."
        ),
        "caribbean_example": (
            "In southern St. Elizabeth, vegetable growers in an FAO case study paired drip lines with "
            "rainwater collected from rooftops. Gravity supplied the pressure from an elevated tank, which "
            "helped growers supplement purchased water during dry spells. The study reported higher "
            "net production values for tomatoes and sweet peppers under the combined system "
            "(Food and Agriculture Organization of the United Nations [FAO], 2019)."
        ),
        "practical_notes": (
            "Before setting a schedule, run the system and check the soil beside and below a few emitters. "
            "Water tends to spread less sideways in sandy soils than in finer soils. A filter helps "
            "protect small emitters from sediment, and a gravity-fed setup needs drip lines that work at "
            "the pressure it can supply (Brouwer et al., 1988; FAO, 2019)."
        ),
        "summary": "Drip irrigation delivers small amounts of water directly to the soil near crop roots.",
        "how_it_works": (
            "A water supply feeds narrow tubes or drip tape laid along the crop rows. Small outlets "
            "called emitters release water slowly. A filter helps prevent clogging, and the farmer "
            "adjusts watering time to suit the crop and how quickly the soil absorbs water."
        ),
        "advantages": [
            "- **Saves water.** Wetting a smaller area can reduce evaporation and runoff.",
            "- **Keeps root moisture steadier.** Small, measured applications help avoid big swings between wet and dry soil.",
            "- **Can reduce weeds.** The ground between crop rows stays drier, so fewer weeds may sprout there.",
            "- **Can reduce some leaf diseases.** Drip lines leave most foliage dry, which helps with diseases that spread in wet conditions.",
            "- **Makes scheduled watering easier.** A timer or controller can run the lines on a set schedule.",
        ],
        "images": [
            ("assests/Drip_Irrigation_Image.jpg", "Drip irrigation"),
            (
                "assests/Drip Irrigation (with plastic bottles).jpg",
                "Drip irrigation with plastic bottles",
            ),
        ],
    }


def rainwater_harvesting():
    # Returns the details for rainwater harvesting
    return {
        "question": "What is rainwater harvesting?",
        "definition": (
            "Jamaica’s National Irrigation Commission Limited (n.d.) describes rainwater harvesting as "
            "“the gathering of rainwater and its storage and use for domestic, agricultural or industrial "
            "purposes” (What Is Rainwater Harvesting? section, para. 1)."
        ),
        "caribbean_example": (
            "The southern St. Elizabeth project used rooftop collection to supplement water for vegetable "
            "farms. This is one example of how harvested rain can feed drip lines through a dry spell "
            "(FAO, 2019)."
        ),
        "practical_notes": (
            "Estimate how much water the roof can collect and how much the crops will need before choosing "
            "a tank. As a starting estimate, 1 mm of rain on 1 m² of roof provides up to 1 litre before "
            "losses. Plan for a screen, a covered tank, an outlet for watering, and an overflow that "
            "carries excess water away from foundations or beds (National Irrigation Commission Limited, "
            "n.d.; Stringer et al., 2017)."
        ),
        "summary": "Rainwater harvesting means collecting rain and storing it for later use on the farm.",
        "how_it_works": (
            "Gutters carry roof runoff through a screen to a covered tank. A first-flush diverter "
            "sends the first, often dirtier flow away from the tank. Stored water can then be "
            "drawn through a tap or fed into a suitable irrigation system (Stringer et al., 2017)."
        ),
        "advantages": [
            "- **Provides a reserve during dry spells.** Stored rain can water crops between rainfall events.",
            "- **Can lower water bills.** Using stored rain for irrigation can reduce how much piped or delivered water a farm buys.",
            "- **Can reduce pumping needs.** An elevated tank can feed a suitable low-pressure drip system by gravity.",
            "- **Reduces runoff from the roof.** A tank with room to spare captures water that would otherwise flow onto the ground.",
            "- **Helps protect soil below outlets.** Capturing and directing runoff helps prevent concentrated roof water from washing soil away.",
        ],
        "images": [
            (
                "assests/Rainwater harvesting demostration.jpg",
                "Rainwater harvesting demonstration",
            ),
            (
                "assests/Rainwater Harvesting with Plastic Drum.jpg",
                "Rainwater storage in a plastic drum",
            ),
        ],
    }


def mulching():
    # Returns the details for mulching
    return {
        "question": "What is mulching?",
        "definition": (
            "Harrison (2011) defines mulch as “material that covers the soil surface around and under "
            "plants to protect and improve the area” (para. 1). Mulching is the practice of applying that "
            "cover."
        ),
        "caribbean_example": (
            "In parts of Jamaica with low rainfall, farmers have used mats of dried Guinea grass to "
            "conserve soil moisture during dry periods (FAO, 2020)."
        ),
        "practical_notes": (
            "Use dry plant material if the goal is to add organic matter as it breaks down. Choose "
            "material with few weed seeds and check it after heavy rain or wind. If you use plastic mulch, "
            "plan how to remove it at the end of the crop (Harrison, 2011)."
        ),
        "summary": (
            "Mulching means covering the soil around crops with a material such as dry leaves, "
            "straw, or leftover plant stems."
        ),
        "how_it_works": (
            "Spread mulch over exposed soil and leave a gap around plant stems. The layer shades "
            "the soil and cushions raindrops. Plant-based mulch breaks down over time, so add more "
            "when bare soil starts to show."
        ),
        "advantages": [
            "- **Keeps moisture in the soil.** Mulch slows evaporation, especially during hot, dry weather.",
            "- **Suppresses many weeds.** Blocking light makes it harder for some weeds to sprout and grow.",
            "- **Moderates soil temperature.** The cover shades the soil during the hottest part of the day.",
            "- **Protects topsoil from rain.** Mulch softens the impact of raindrops that can loosen and wash away soil.",
            "- **Adds organic matter.** Plant-based mulch breaks down and feeds soil organisms.",
        ],
        "images": [
            ("assests/Mulching with Hay.jpg", "Mulching with hay"),
            (
                "assests/Mulching with plastic film.jpg",
                "Mulching with plastic film",
            ),
        ],
    }


def cover_cropping():
    # Returns the details for cover cropping
    return {
        "question": "What is cover cropping?",
        "definition": (
            "Castro and Smith (n.d.) describe a cover crop as a “short-term crop” grown to “add nutrients "
            "for the next crop, to protect the soil surface, and to improve the topsoil” (p. 1)."
        ),
        "caribbean_example": (
            "The Caribbean Plant Materials Program established a demonstration plot in Mayagüez, Puerto "
            "Rico, in 2022. It included sunn hemp, cowpea, sorghum–sudangrass, and a mixed planting. The "
            "demonstration offers examples of tropical covers to investigate for local conditions (Natural "
            "Resources Conservation Service, n.d.-a)."
        ),
        "practical_notes": (
            "Pick the cover for a job and a planting window. A legume such as cowpea can contribute "
            "nitrogen, while a dense grass cover can hold soil and crowd out weeds. If you grow a cover "
            "alongside a crop, check that it leaves enough light, water, and space for that crop (Castro & "
            "Smith, n.d.)."
        ),
        "summary": "Cover cropping means growing plants mainly to protect and improve the soil.",
        "how_it_works": (
            "Plant a cover crop between harvests or between rows of trees. Its leaves cover the "
            "ground and its roots hold soil in place. Before sowing the next crop, farmers can cut "
            "the cover crop and leave the cut material on the soil."
        ),
        "advantages": [
            "- **Reduces erosion.** Leaves cushion rainfall and roots help hold topsoil in place.",
            "- **Can suppress weeds.** A dense cover competes with weeds for light and space.",
            "- **Builds organic matter.** Roots and stems add plant material to the soil as they decompose.",
            "- **Can contribute nitrogen.** Legumes such as cowpea work with root bacteria to capture nitrogen from the air. Some becomes available when their residues break down.",
            "- **Can catch leftover nutrients.** Cover crops such as grasses take up some of the nitrate left after harvest, so less can wash below the roots.",
        ],
        "images": [
            (
                "assests/Cover Cropping Example.jpg",
                "Cover cropping in practice",
            ),
            (
                "assests/Cover Cropping Example 2.jpg",
                "Another example of cover cropping",
            ),
        ],
    }


def crop_rotation():
    # Returns the details for crop rotation
    return {
        "question": "What is crop rotation?",
        "definition": (
            "Gardner (2022) defines crop rotation as “the practice of changing the family of crops you "
            "grow each season in a particular space” (para. 2)."
        ),
        "caribbean_example": (
            "RADA included crop rotation in its 2026 sustainable land management training initiative for "
            "farmers around Annotto Bay, St. Mary, Jamaica (Brown, 2026)."
        ),
        "practical_notes": (
            "Keep a sketch of your beds and jot down what grew in each one. For example, a Jamaican grower "
            "might follow a pepper crop with beans or maize. Switching from peppers to tomatoes keeps the "
            "same plant family in the bed and can carry over some of the same pest and disease problems "
            "(Gardner, 2022)."
        ),
        "summary": (
            "Crop rotation is a planned sequence of different crops on the same ground. A farmer "
            "might plant beans one season and maize the next."
        ),
        "how_it_works": (
            "Choose crops from different plant families and alternate them across seasons. A pest "
            "that depends on beans may struggle to multiply in maize. Farmers can also rotate crops "
            "with different root depths and include a cover crop between harvests."
        ),
        "advantages": [
            "- **Can interrupt pest and disease cycles.** Some pests and diseases build up more slowly when their usual crop is absent.",
            "- **Makes better use of available nutrients.** Crops with different root depths can draw nutrients from different soil layers.",
            "- **Can provide nitrogen for the next crop.** Some nitrogen in legume roots and leftover stems becomes available as they break down.",
            "- **Can build soil organic matter.** Crops that leave plenty of roots and stems contribute material that feeds soil organisms.",
            "- **Helps limit erosion.** A rotation with good ground cover leaves less bare soil exposed between harvests.",
        ],
        "images": [
            ("assests/Crop Rotation Example.jpg", "Crop rotation example"),
            (
                "assests/Crop Rotation Example 2.jpg",
                "Another example of crop rotation",
            ),
        ],
    }


def agroforestry_and_windbreaks():
    # Returns the details for agroforestry and windbreaks
    return {
        "question": "What are agroforestry and windbreaks?",
        "definition": (
            "Agroforestry is “the intentional growing of trees and shrubs in combination with crops or "
            "forage” (Natural Resources Conservation Service, n.d.-b, Agroforestry Defined section, para. "
            "1). Windbreaks are plantings of trees or shrubs “that reduce wind speed in an agricultural "
            "area” (Wyatt et al., n.d., Quick Facts section, para. 1)."
        ),
        "caribbean_example": (
            "In Jamaica’s Blue Mountains, a project documented by the United Nations Development Programme "
            "planted trees on farms and supported agroforestry to reduce erosion risk and help maintain "
            "conditions suited to coffee (United Nations Development Programme, n.d.). In Haiti, "
            "pea growers in Bainet and Grand Goâve used living barriers of hedges, trees, and tall "
            "grass to shelter fields and stabilize soil (FAO, 2019)."
        ),
        "practical_notes": (
            "Look for the direction strong winds usually come from before placing a shelter row. Consider "
            "how tall and wide trees will grow and leave room between the shelter and crops that need full "
            "sun. A field windbreak shelters crops primarily on the downwind side, and trees near the crop "
            "may compete for light and water (Wyatt et al., n.d.)."
        ),
        "summary": (
            "Agroforestry combines trees or shrubs with crops or livestock. A living windbreak is a "
            "row of trees or shrubs that shelters part of the farm from wind."
        ),
        "how_it_works": (
            "Farmers plant a windbreak across the direction of the main winds. Branches and leaves "
            "let some air through while slowing it. The choice of species and spacing matters "
            "because nearby crops also need enough light and water."
        ),
        "advantages": [
            "- **Can reduce crop damage.** Shelter helps protect stems, leaves, and fruit from strong winds and blowing grit.",
            "- **Protects topsoil.** Slower winds carry away less loose soil.",
            "- **Can reduce drying.** Sheltered crops and soil can lose moisture more slowly when drying winds ease.",
            "- **Supports pollinators.** Suitable flowering trees and shrubs can provide food and shelter for useful insects.",
            "- **Can supply additional products.** Depending on the species, the windbreak may also yield fruit, nuts, or other farm products.",
        ],
        "images": [
            (
                "assests/Agroforestry In Practice.jpg",
                "Agroforestry in practice",
            ),
            (
                "assests/Agroforestry Example 2.jpg",
                "Another example of agroforestry",
            ),
        ],
    }


def hurricane_resistant_greenhouses():
    # Returns the details for hurricane-resistant greenhouses
    return {
        "question": "What are hurricane-resistant greenhouses?",
        "definition": (
            "Jamaica’s agriculture minister described the greenhouse designs planned for model farms as "
            "“reinforced greenhouses that are designed to withstand stronger storms” (as cited in Weston, "
            "2026, paragraph beginning “Mr. Green explained”). On this page, hurricane resistance means "
            "designing the structure for expected local wind loads."
        ),
        "caribbean_example": (
            "In June 2026, the Jamaica Social Investment Fund announced plans for climate-resilient "
            "greenhouses in four parishes as part of Hurricane Melissa recovery. The plans also include "
            "rainwater harvesting and irrigation infrastructure (Bartley, 2026)."
        ),
        "practical_notes": (
            "Ask a qualified local professional to confirm the design wind load for the site and to review "
            "the frame, bracing, covering, and anchorage as a system. Wind can push on one side and pull "
            "upward on the roof, and openings can increase the pressure inside. Follow the operating and "
            "storm-preparation instructions for your particular structure (Bartok, 2024)."
        ),
        "summary": (
            "These are greenhouses designed for the wind conditions at their site. They shelter "
            "crops during everyday weather and can reduce the risk of storm damage."
        ),
        "how_it_works": (
            "Bracing stiffens the frame, and anchors connect it to a foundation to resist lifting. "
            "Coverings, vents, and doors are part of the wind design. A local building professional "
            "can check the wind rating and foundation. During normal growing conditions, vents also "
            "help release heat and humid air."
        ),
        "advantages": [
            "- **Reduces the chance of structural damage.** A properly rated frame, foundation, and anchors help withstand strong wind forces.",
            "- **Shields crops from heavy rain.** An intact roof keeps direct downpours off leaves, flowers, and fruit.",
            "- **Gives farmers more control over watering.** Sheltered beds can receive measured amounts through irrigation.",
            "- **Can reduce some moisture-related diseases.** Good ventilation and careful watering help keep foliage from staying wet.",
            "- **Can extend the growing season.** A protected space can make it possible to grow through periods when outdoor conditions are less suitable.",
        ],
        "images": [
            (
                "assests/Hurricane Resistant Greenhouse.jpg",
                "Hurricane-resistant greenhouse",
            ),
            (
                "assests/Geodesic Hurricane-Resistant Greenhouse.jpg",
                "Geodesic hurricane-resistant greenhouse",
            ),
        ],
    }


def solar_powered_irrigation():
    # Returns the details for solar-powered irrigation systems
    return {
        "question": "What is solar-powered irrigation?",
        "definition": (
            "Hartung and Pluschke (2018) define solar-powered irrigation systems as “solar-powered pumps "
            "being used for irrigation” (p. 6)."
        ),
        "caribbean_example": (
            "In 2022, FAO reported that five farmers at Amity Hall Agro Park in St. Catherine were slated "
            "to receive climate-smart equipment, including solar-powered pumping and open-field drip "
            "irrigation, through the Resilient Caribbean Initiative (FAO, 2022)."
        ),
        "practical_notes": (
            "Before buying a pump, estimate water demand during the driest growing period and how far the "
            "pump must lift water. Compare pump performance at that lift, and consider tank storage for "
            "times when the sun is weak. Keep withdrawals within what the water source can replenish "
            "(Hartung & Pluschke, 2018; Welsien & Scalise, 2018)."
        ),
        "summary": "Solar-powered irrigation uses electricity from sunlight to pump water for crops.",
        "how_it_works": (
            "Solar panels power a pump that moves water to the field or to a tank for later use. "
            "Stored water can be used when sunshine is weak. The farmer checks crop needs and "
            "watches how much water is drawn so the source can keep up."
        ),
        "advantages": [
            "- **Can lower fuel costs.** Sunlight can replace some or all of the diesel used to run a pump.",
            "- **Works away from the electricity grid.** Panels can provide power near the water source or field.",
            "- **Can reduce emissions during pumping.** Using solar power in place of a diesel pump avoids burning fuel during those hours.",
            "- **Can make watering times more flexible.** A storage tank lets the farm pump when the sun is strong and irrigate later.",
            "- **Pairs with water-efficient irrigation.** A suitably designed drip system can deliver the pumped water close to the roots.",
        ],
        "images": [
            (
                "assests/Solar-Powered Irrigation System.jpg",
                "Solar-powered irrigation system",
            ),
            (
                "assests/Solar-Powered Irrigation System Example 2.jpeg",
                "Another example of solar-powered irrigation",
            ),
        ],
    }


def contour_cropping():
    # Returns the details for contour cropping
    return {
        "question": "What is contour cropping?",
        "definition": (
            "The Jamaica Information Service (2020) explains that in contour cropping, “furrows or "
            "trenches are made across slopes where crops are grown” (Contour Cropping section, para. 1). "
            "The rows follow the hill’s contours, close to the same elevation along each row."
        ),
        "caribbean_example": (
            "RADA included contour farming and drainage guidance in its sustainable land management "
            "training initiative around Annotto Bay, St. Mary (Brown, 2026)."
        ),
        "practical_notes": (
            "Before setting out rows, walk the field and look for existing runoff paths. Rows near the "
            "contour can slow shallow runoff and give water more time to soak in. Where flow collects, "
            "plan a protected outlet or grassed waterway with local advice. Contour rows work best as part "
            "of a wider erosion-control plan when storms bring heavy rain (Natural Resources Conservation "
            "Service, 2017)."
        ),
        "summary": (
            "Contour cropping means planting across a hillside in rows that follow the land’s "
            "natural curves."
        ),
        "how_it_works": (
            "Ridges and shallow furrows across the slope catch and slow water as it moves downhill. "
            "The row layout depends on the steepness and shape of the land. Where runoff collects, "
            "a stable grass-covered channel can help carry excess water away."
        ),
        "advantages": [
            "- **Keeps fertile topsoil on the field.** Slower runoff is less likely to strip soil away or cut small channels.",
            "- **Helps water soak into the soil.** Water held back by the rows has more time to enter the ground.",
            "- **Sends less sediment into streams.** When less soil washes off the field, less mud reaches nearby waterways.",
            "- **Can reduce nutrient runoff.** Slowing runoff and soil loss can reduce the fertilizer nutrients carried off the field.",
            "- **Can reduce pesticide runoff.** Less flowing water and sediment can carry fewer pesticide residues into surface water.",
        ],
        "images": [
            (
                "assests/Cotour cropping example 1.jpg",
                "Contour cropping example",
            ),
            (
                "assests/Contour Cropping Example 2.jpg",
                "Another example of contour cropping",
            ),
        ],
    }


def get_technique(technique_number):
    # Calls the function for the technique number
    match technique_number:
        case 1:  # Drip Irrigation Farming Technique
            return drip_irrigation()
        case 2:  # Rainwater Harvesting Farming Technique
            return rainwater_harvesting()
        case 3:  # Mulching Farming Technique
            return mulching()
        case 4:  # Cover Cropping Farming Technique
            return cover_cropping()
        case 5:  # Crop Rotation Farming Technique
            return crop_rotation()
        case 6:  # Agroforestry and Windbreaks Farming Technique
            return agroforestry_and_windbreaks()
        case 7:  # Hurricane-Resistant Greenhouses Farming Technique
            return hurricane_resistant_greenhouses()
        case 8:  # Solar-Powered Irrigation Systems Farming Technique
            return solar_powered_irrigation()
        case 9:  # Contour Cropping Farming Technique
            return contour_cropping()
        case _:
            raise ValueError(
                f"Farming Technique Number does not exist : {technique_number}"
            )


def show_technique(technique_name, technique):
    # Displays the text and photos for one farming technique
    with st.container(border=True):
        st.header(technique_name)
        text_column, image_column = st.columns([2, 1], gap="large")

        with (
            text_column
        ):  # This stores the left column where the farming technique text is displayed
            st.subheader(technique["question"])
            st.write(technique["summary"])
            st.write(technique["definition"])
            st.subheader("How does it work?")
            st.write(technique["how_it_works"])
            st.subheader("Caribbean example")
            st.write(technique["caribbean_example"])
            st.subheader("On-farm considerations")
            st.write(technique["practical_notes"])
            st.subheader("Advantages")
            for advantage in technique["advantages"]:
                st.write(advantage)

        # This stack the photos in the column beside the text
        with image_column:
            for image_path, caption in technique["images"]:
                st.image(image_path, caption=caption, width="stretch")


# This get the details and show each technique in number order
for technique_number, technique_name in technique_names.items():
    technique = get_technique(technique_number)
    show_technique(technique_name, technique)
