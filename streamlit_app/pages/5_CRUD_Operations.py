import streamlit as st
import pandas as pd

from db_connection import get_connection

st.set_page_config(
    page_title="CRUD Operations",
    page_icon="🛠",
    layout="wide"
)

st.title("🛠 Food Listings CRUD Operations")

conn = get_connection()
cursor = conn.cursor()

# =====================================
# PROVIDER DATA
# =====================================

provider_df = pd.read_sql(
    """
    SELECT
        Provider_ID,
        Name,
        Type
    FROM Providers
    ORDER BY Name
    """,
    conn
)

provider_dict = {
    f"{row['Provider_ID']} - {row['Name']}":
    (
        row["Provider_ID"],
        row["Type"]
    )
    for _, row in provider_df.iterrows()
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

    st.subheader("Add New Food Listing")

    food_id = st.number_input(
        "Food ID",
        min_value=1001,
        step=1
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

    st.info(
        f"Provider Type: {provider_type}"
    )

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

    if st.button("Add Food Listing"):

        try:

            cursor.execute(
                """
                INSERT INTO Food_Listings
                (
                    Food_ID,
                    Food_Name,
                    Quantity,
                    Expiry_Date,
                    Provider_ID,
                    Provider_Type,
                    Location,
                    Food_Type,
                    Meal_Type
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    food_id,
                    food_name,
                    quantity,
                    expiry_date,
                    provider_id,
                    provider_type,
                    location,
                    food_type,
                    meal_type
                )
            )

            conn.commit()

            st.success(
                "Food Listing Added Successfully"
            )

        except Exception as e:

            st.error(str(e))

# =====================================
# READ
# =====================================

with tabs[1]:

    st.subheader("View Food Listings")

    record_limit = st.selectbox(
        "Number of Records",
        [10, 50, 100, 500, 1000]
    )

    query = f"""
    SELECT TOP {record_limit}
        *
    FROM Food_Listings
    ORDER BY Food_ID
    """

    df = pd.read_sql(
        query,
        conn
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    st.write(
        f"Showing {len(df)} records"
    )

# =====================================
# UPDATE
# =====================================

with tabs[2]:

    st.subheader(
        "Update Food Quantity"
    )

    update_id = st.number_input(
        "Food ID",
        min_value=1,
        key="update_id"
    )

    if st.button(
        "Search Food",
        key="search_food"
    ):

        search_df = pd.read_sql(
            f"""
            SELECT *
            FROM Food_Listings
            WHERE Food_ID = {update_id}
            """,
            conn
        )

        if len(search_df) > 0:

            st.dataframe(
                search_df,
                use_container_width=True
            )

        else:

            st.warning(
                "Food ID not found"
            )

    new_quantity = st.number_input(
        "New Quantity",
        min_value=1,
        key="new_qty"
    )

    if st.button(
        "Update Quantity"
    ):

        cursor.execute(
            """
            UPDATE Food_Listings
            SET Quantity = ?
            WHERE Food_ID = ?
            """,
            (
                new_quantity,
                update_id
            )
        )

        conn.commit()

        st.success(
            "Quantity Updated Successfully"
        )

# =====================================
# DELETE
# =====================================

with tabs[3]:

    st.subheader(
        "Delete Food Listing"
    )

    delete_id = st.number_input(
        "Food ID",
        min_value=1,
        key="delete_id"
    )

    if st.button(
        "Preview Record"
    ):

        preview_df = pd.read_sql(
            f"""
            SELECT *
            FROM Food_Listings
            WHERE Food_ID = {delete_id}
            """,
            conn
        )

        if len(preview_df) > 0:

            st.dataframe(
                preview_df,
                use_container_width=True
            )

        else:

            st.warning(
                "Food ID not found"
            )

    confirm_delete = st.checkbox(
        "I confirm deletion"
    )

    if st.button(
        "Delete Record"
    ):

        if confirm_delete:

            cursor.execute(
                """
                DELETE FROM Food_Listings
                WHERE Food_ID = ?
                """,
                (
                    delete_id,
                )
            )

            conn.commit()

            st.success(
                "Record Deleted Successfully"
            )

        else:

            st.warning(
                "Please confirm deletion first"
            )