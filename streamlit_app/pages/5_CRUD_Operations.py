import streamlit as st
import pandas as pd

from data_loader import (
    providers,
    food
)

st.set_page_config(
    page_title="CRUD Operations",
    page_icon="🛠",
    layout="wide"
)

st.title("🛠 Food Listings CRUD Operations")

CSV_PATH = "../Data/food_listings_data.csv"

provider_dict = {
    f"{row['Provider_ID']} - {row['Name']}":
    (
        row["Provider_ID"],
        row["Type"]
    )
    for _, row in providers.iterrows()
}

tabs = st.tabs(
    [
        "➕ Create",
        "📖 Read",
        "✏️ Update",
        "🗑 Delete"
    ]
)

# =====================================
# CREATE
# =====================================

with tabs[0]:

    st.subheader("➕ Add New Food Listing")

    next_id = int(food["Food_ID"].max()) + 1

    st.info(
        f"Next Available Food ID: {next_id}"
    )

    food_name = st.text_input(
        "Food Name"
    )

    quantity = st.number_input(
        "Quantity",
        min_value=1
    )

    expiry_date = st.date_input(
        "Expiry Date"
    )

    selected_provider = st.selectbox(
        "Select Provider",
        list(provider_dict.keys())
    )

    provider_id = provider_dict[
        selected_provider
    ][0]

    provider_type = provider_dict[
        selected_provider
    ][1]

    location = st.text_input(
        "Location"
    )

    food_type = st.selectbox(
        "Food Type",
        [
            "Vegetarian",
            "Non-Vegetarian",
            "Vegan"
        ]
    )

    meal_type = st.selectbox(
        "Meal Type",
        [
            "Breakfast",
            "Lunch",
            "Dinner",
            "Snacks"
        ]
    )

    if st.button(
        "Add Food Listing"
    ):

        new_row = pd.DataFrame({

            "Food_ID":
            [next_id],

            "Food_Name":
            [food_name],

            "Quantity":
            [quantity],

            "Expiry_Date":
            [expiry_date],

            "Provider_ID":
            [provider_id],

            "Provider_Type":
            [provider_type],

            "Location":
            [location],

            "Food_Type":
            [food_type],

            "Meal_Type":
            [meal_type]

        })

        updated_food = pd.concat(
            [food, new_row],
            ignore_index=True
        )

        updated_food.to_csv(
            CSV_PATH,
            index=False
        )

        st.success(
            "Food Listing Added Successfully"
        )

# =====================================
# READ
# =====================================

with tabs[1]:

    st.subheader(
        "📖 View Food Listings"
    )

    search_id = st.text_input(
        "Search Food ID (optional)"
    )

    display_df = food.copy()

    if search_id:

        display_df = display_df[
            display_df["Food_ID"]
            .astype(str)
            .str.contains(search_id)
        ]

    st.dataframe(
        display_df,
        use_container_width=True,
        height=500
    )

    st.success(
        f"Showing {len(display_df)} Records"
    )

# =====================================
# UPDATE
# =====================================

with tabs[2]:

    st.subheader(
        "✏️ Update Food Quantity"
    )

    update_id = st.number_input(
        "Food ID",
        min_value=1,
        step=1
    )

    record = food[
        food["Food_ID"] == update_id
    ]

    if len(record) > 0:

        st.dataframe(
            record,
            use_container_width=True
        )

        new_quantity = st.number_input(
            "New Quantity",
            min_value=1,
            value=int(
                record.iloc[0]["Quantity"]
            )
        )

        if st.button(
            "Update Quantity"
        ):

            food.loc[
                food["Food_ID"]
                == update_id,
                "Quantity"
            ] = new_quantity

            food.to_csv(
                CSV_PATH,
                index=False
            )

            st.success(
                "Quantity Updated Successfully"
            )

    else:

        st.warning(
            "Food ID Not Found"
        )

# =====================================
# DELETE
# =====================================

with tabs[3]:

    st.subheader(
        "🗑 Delete Food Listing"
    )

    delete_id = st.number_input(
        "Food ID to Delete",
        min_value=1,
        step=1
    )

    delete_record = food[
        food["Food_ID"] == delete_id
    ]

    if len(delete_record) > 0:

        st.dataframe(
            delete_record,
            use_container_width=True
        )

        confirm = st.checkbox(
            "I Confirm Deletion"
        )

        if st.button(
            "Delete Record"
        ):

            if confirm:

                updated_food = food[
                    food["Food_ID"]
                    != delete_id
                ]

                updated_food.to_csv(
                    CSV_PATH,
                    index=False
                )

                st.success(
                    "Record Deleted Successfully"
                )

            else:

                st.warning(
                    "Please Confirm Deletion"
                )

    else:

        st.warning(
            "Food ID Not Found"
        )