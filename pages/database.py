import streamlit as st
import pandas as pd
import psycopg2

columns = {
    "enrollee_id": "INTEGER",
    "city_development_index": "DOUBLE PRECISION",
    "gender": "TEXT",
    "relevent_experience": "TEXT",
    "enrolled_university": "TEXT",
    "education_level": "TEXT",
    "major_discipline": "TEXT",
    "experience": "TEXT",
    "company_size": "TEXT",
    "company_type": "TEXT",
    "last_new_job": "TEXT",
    "training_hours": "INTEGER",
    "target": "DOUBLE PRECISION"
}


# Connect to PostgreSQL
def connect(database="final_project"):
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database=database,
        user="my_admin",
        password="my_password"
    )


# Create database
def create_database():
    conn = connect("postgres")
    conn.autocommit = True
    cur = conn.cursor()

    cur.execute(
        "SELECT 1 FROM pg_database WHERE datname = %s",
        ("final_project",)
    )

    if cur.fetchone() is None:
        cur.execute("CREATE DATABASE final_project")

    cur.close()
    conn.close()


# Create table
def create_table():
    fields = ", ".join(
        f"{name} {dtype} NOT NULL"
        for name, dtype in columns.items()
    )

    names = ", ".join(columns)

    with connect() as conn:
        with conn.cursor() as cur:
            cur.execute(f"""
                CREATE TABLE IF NOT EXISTS employees (
                    record_id SERIAL PRIMARY KEY,
                    {fields},
                    UNIQUE ({names})
                )
            """)


# Detect duplicate records
def is_duplicate(cur, row):
    conditions = " AND ".join(
        f"{col} = %s" for col in columns
    )

    cur.execute(
        f"SELECT 1 FROM employees WHERE {conditions}",
        row
    )

    return cur.fetchone() is not None


# Insert dataset
def insert_dataset(df):
    inserted = 0
    duplicates = 0

    names = ", ".join(columns)
    placeholders = ", ".join(["%s"] * len(columns))

    with connect() as conn:
        with conn.cursor() as cur:
            for row in df[list(columns)].itertuples(
                index=False, name=None
            ):
                if is_duplicate(cur, row):
                    duplicates += 1
                else:
                    cur.execute(f"""
                        INSERT INTO employees ({names})
                        VALUES ({placeholders})
                        ON CONFLICT DO NOTHING
                    """, row)

                    inserted += cur.rowcount
                    duplicates += 1 - cur.rowcount

    return inserted, duplicates


# Search records
def search_records(gender="All", education="All"):
    query = "SELECT * FROM employees WHERE 1=1"
    params = []

    if gender != "All":
        query += " AND gender = %s"
        params.append(gender)

    if education != "All":
        query += " AND education_level = %s"
        params.append(education)

    query += " ORDER BY record_id"

    with connect() as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)
            return pd.DataFrame(
                cur.fetchall(),
                columns=[col[0] for col in cur.description]
            )


# Update record
def update_record(record_id, hours):
    with connect() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE employees
                SET training_hours = %s
                WHERE record_id = %s
            """, (hours, record_id))

            return cur.rowcount


# Streamlit page
def database_show():
    st.header("Step 2. Database Management")

    if "df" not in st.session_state:
        st.warning("Please upload the dataset in Step 1.")
        return

    df = st.session_state["df"]

    try:
        create_database()
        create_table()
        st.success("Connected to PostgreSQL successfully.")

        st.subheader("Insert Dataset")

        if st.button("Insert Dataset"):
            if df[list(columns)].isnull().any().any():
                st.error("Dataset contains missing values.")
            else:
                inserted, duplicates = insert_dataset(df)
                st.success(f"Inserted: {inserted} records")
                st.info(f"Duplicates skipped: {duplicates}")

        st.subheader("Search Records")

        gender = st.selectbox(
            "Gender", ["All", "Male", "Female"]
        )

        education = st.selectbox(
            "Education Level",
            ["All", "Graduate", "Masters", "Phd"]
        )

        records = search_records(gender, education)

        st.subheader("Update Record")

        if not records.empty:
            record_id = st.selectbox(
                "Record ID",
                records["record_id"].tolist()
            )

            hours = st.number_input(
                "New Training Hours",
                min_value=0,
                value=100
            )

            if st.button("Update Record"):
                updated = update_record(
                    int(record_id), int(hours)
                )
                st.success(f"Updated {updated} record(s).")
                records = search_records(gender, education)

        st.write(f"Records found: {len(records)}")
        st.dataframe(records)

    except Exception as e:
        st.error(str(e))