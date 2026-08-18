# For handling CSV files
import pandas as pd
# For connecting to PostgreSQL
import psycopg2
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
import json

load_dotenv()

# DB connection and INSERT
def connect_postgres():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection


#### Google Reviews Loading ###

file_path = "Data/Raw/spice_star_google_reviews_665.csv"

# Loading CSV to DataFrame
def read_google_review(file_path):
    # Load google reviews CSV into a DataFrame
    google_rv_df = pd.read_csv(file_path)

    return google_rv_df

# Validate columns in CSV loaded
def validate_columns(google_rv_df):
        # map the csv columns according to DB columns
        column_map = {
            "source_review_id" : "review_id",
            "source_restaurant_id" : "source_restaurant_id",
            "source_platform_id" : "source_platform_id",
            "review_text" : "review_text",
            "review_rating_original":"rating_original",
            "review_rating_scale":"rating_scale",
            "review_date" : "review_date",
            "review_language" : "review_language",
            "review_url": "review_URL"
        }

        required_cols_source = list(column_map.keys())

        # Check id the CSV has any columns missing
        missing_source_cols = [
            col for col in required_cols_source
            if col not in google_rv_df.columns
        ]

        if missing_source_cols:
            raise ValueError(
            f"Execution stopped: Missing source columns: {missing_source_cols}"
            )

        google_rv_df = google_rv_df.rename(columns=column_map)

        # Check if the ID columns in CSV has nulls
        null_check_fields = [
            "review_id",
            "source_restaurant_id",
            "source_platform_id"
            ]

        if google_rv_df[null_check_fields].isnull().any().any():
            raise ValueError(
            f"Execution stopped: Execution stopped: 'id' column has blank values."
            )
    
        return google_rv_df
    
# Change datatype of review_date column from Str to timestamp
def review_date_type(google_rv_df):
    google_rv_df["review_date"] = pd.to_datetime(google_rv_df["review_date"],format="mixed",dayfirst=True,errors="raise")

    return google_rv_df

# extract title from review_text
def extract_title(google_rv_df):
    # extract title from review text
    google_rv_df["review_title"] =  (
    google_rv_df["review_text"]
    .str.split("|", n=1)
    .str[0]
    .str.strip())

    # remove the title text from review text as we extracted to a new column
    google_rv_df["review_text"] = (
    google_rv_df["review_text"]
    .str.split("|", n=1)
    .str[1]
    .str.strip())

    return google_rv_df

# Check for duplicate review_id's
def duplicate_record_check(google_rv_df):
    if google_rv_df["review_id"].duplicated().any():
        raise ValueError("Duplicate review_id found in source data.")

    return google_rv_df

# Convert blanks to NULL
def Blank_to_NULL(google_rv_df):
    google_rv_df = google_rv_df.astype(object).where(
    pd.notnull(google_rv_df),
    None)

    return google_rv_df

# Fix the column sequence to align with DB columns
def column_sequence(google_rv_df):
    column_order = [
    "review_id",
    "source_restaurant_id",
    "source_platform_id",
    "review_title",
    "review_text",
    "review_date",
    "rating_original",
    "rating_scale",
    "review_URL",
    "review_language"
    ]
    
    google_rv_df = google_rv_df[column_order]
    return google_rv_df

# Trigger the above functions
def extract_google_reviews(file_path):

    google_reviews = read_google_review(file_path)

    google_reviews = validate_columns(google_reviews)

    google_reviews = review_date_type(google_reviews)

    google_reviews = extract_title(google_reviews)

    google_reviews = duplicate_record_check(google_reviews)

    google_reviews = column_sequence(google_reviews)

    google_reviews = Blank_to_NULL(google_reviews)

    return google_reviews

google_reviews = extract_google_reviews(file_path)


def load_google_reviews(google_rv_df):

    connection = connect_postgres()
    cursor = connection.cursor()

    platform_id = google_rv_df["source_platform_id"].iloc[0]

    delete_query = """DELETE FROM review_intelligence_raw.reviews_raw_data WHERE source_platform_id = %s;"""

    cursor.execute(delete_query, (platform_id,))

    insert_query = """
        INSERT INTO review_intelligence_raw.reviews_raw_data (
            review_id,
            source_restaurant_id,
            source_platform_id,
            review_title,
            review_text,
            review_date,
            rating_original,
            rating_scale,
            review_URL,
            review_language
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)

        ON CONFLICT (review_id)
        DO NOTHING;
        """

    for _, row in google_rv_df.iterrows():

        cursor.execute(
            insert_query,
            (
                row["review_id"],
                row["source_restaurant_id"],
                row["source_platform_id"],
                row["review_title"],
                row["review_text"],
                row["review_date"],
                row["rating_original"],
                row["rating_scale"],
                row["review_URL"],
                row["review_language"]
            )
        )

    connection.commit()

    cursor.close()
    connection.close()

    print("Google reviews load completed successfully.")
# DB connection and INSERT complete

# Trigger DB raw table load
load_google_reviews(google_reviews)

#### Google Reviews Loading Complete###



#### Zomato/Swiggy Reviews Loading ###

file_path = "Data/Raw/spice_star_zomato_swiggy_reviews_230.xlsx"

# Loading excel to DataFrame
def read_OP_review(file_path):
    # Load online platform reviews CSV into a DataFrame
    OP_rv_df = pd.read_excel(file_path)

    return OP_rv_df

# Validate columns in CSV loaded
def validate_columns(OP_rv_df):
        # map the csv columns according to DB columns
        column_map = {
            "source_review_id" : "review_id",
            "source_restaurant_id" : "source_restaurant_id",
            "source_platform_id" : "source_platform_id",
            "review_title" : "review_title",
            "review_text" : "review_text",
            "review_rating_original":"rating_original",
            "review_rating_scale":"rating_scale",
            "review_date" : "review_date",
            "review_language" : "review_language",
        }

        required_cols_source = list(column_map.keys())

        # Check id the CSV has any columns missing
        missing_source_cols = [
            col for col in required_cols_source
            if col not in OP_rv_df.columns
        ]

        if missing_source_cols:
            raise ValueError(
            f"Execution stopped: Missing source columns: {missing_source_cols}"
            )

        OP_rv_df = OP_rv_df.rename(columns=column_map)

        # Check if the ID columns in CSV has nulls
        null_check_fields = [
            "review_id",
            "source_restaurant_id",
            "source_platform_id"
            ]

        if OP_rv_df[null_check_fields].isnull().any().any():
            raise ValueError(
            f"Execution stopped: Execution stopped: 'id' column has blank values."
            )
    
        return OP_rv_df
    
# Change datatype of review_date column from Str to timestamp
def review_date_type(OP_rv_df):
    OP_rv_df["review_date"] = pd.to_datetime(OP_rv_df["review_date"],format="mixed",dayfirst=True,errors="raise")

    return OP_rv_df

# Check for duplicate review_id's
def duplicate_record_check(OP_rv_df):
    if OP_rv_df["review_id"].duplicated().any():
        raise ValueError("Duplicate review_id found in source data.")

    return OP_rv_df

# Convert star emoji ratings to numeric rating
def convert_star_to_numeric(OP_rv_df):
    OP_rv_df["rating_original"] = OP_rv_df["rating_original"].str.len().astype(float)

    OP_rv_df["rating_scale"] = 5

    return OP_rv_df

# Add review_URL column as it is not present
def add_review_URL(OP_rv_df):
    OP_rv_df["review_URL"] = None

    return OP_rv_df

# Convert blanks to NULL
def Blank_to_NULL(OP_rv_df):
    OP_rv_df = OP_rv_df.astype(object).where(
    pd.notnull(OP_rv_df),
    None)

    return OP_rv_df

# Fix the column sequence to align with DB columns
def column_sequence(OP_rv_df):
    column_order = [
    "review_id",
    "source_restaurant_id",
    "source_platform_id",
    "review_title",
    "review_text",
    "review_date",
    "rating_original",
    "rating_scale",
    "review_URL",
    "review_language"
    ]
    
    OP_rv_df = OP_rv_df[column_order]
    return OP_rv_df

# Trigger the above functions
def extract_OP_reviews(file_path):

    OP_reviews = read_OP_review(file_path)

    OP_reviews = validate_columns(OP_reviews)

    OP_reviews = review_date_type(OP_reviews)

    OP_reviews = duplicate_record_check(OP_reviews)

    OP_reviews = convert_star_to_numeric(OP_reviews)

    OP_reviews = add_review_URL(OP_reviews)

    OP_reviews = Blank_to_NULL(OP_reviews)

    OP_reviews = column_sequence(OP_reviews)

    return OP_reviews

OP_reviews = extract_OP_reviews(file_path)


def load_OP_reviews(OP_rv_df):

    connection = connect_postgres()
    cursor = connection.cursor()

    platform_id = OP_rv_df["source_platform_id"].unique().tolist()

    delete_query = """DELETE FROM review_intelligence_raw.reviews_raw_data WHERE source_platform_id = ANY(%s);"""

    cursor.execute(delete_query, (platform_id,))

    insert_query = """
        INSERT INTO review_intelligence_raw.reviews_raw_data (
            review_id,
            source_restaurant_id,
            source_platform_id,
            review_title,
            review_text,
            review_date,
            rating_original,
            rating_scale,
            review_URL,
            review_language
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)

        ON CONFLICT (review_id)
        DO NOTHING;
        """

    for _, row in OP_rv_df.iterrows():

        cursor.execute(
            insert_query,
            (
                row["review_id"],
                row["source_restaurant_id"],
                row["source_platform_id"],
                row["review_title"],
                row["review_text"],
                row["review_date"],
                row["rating_original"],
                row["rating_scale"],
                row["review_URL"],
                row["review_language"]
            )
        )

    connection.commit()

    cursor.close()
    connection.close()

    print("Online Platform(Zomato/Swiggy) reviews load completed successfully.")
# DB connection and INSERT complete

# Trigger DB raw table load
load_OP_reviews(OP_reviews)

#### Zomato/Swiggy Reviews Loading complete ###


#### Reddit Reviews Loading ###

file_path = "Data/Raw/spice_star_reddit_posts_160.json"

# Loading JSON to DataFrame
def read_reddit_review(file_path):
    # Load google reviews CSV into a DataFrame
    with open(file_path, "r", encoding="utf-8") as file:
        reddit_data = json.load(file)

    reddit_rv_df = pd.DataFrame(reddit_data)

    return reddit_rv_df

# Validate columns in CSV loaded
def validate_columns(reddit_rv_df):
        # map the csv columns according to DB columns
        column_map = {
            "source_post_id" : "review_id",
            "Post_title" : "review_title",
            "post_text" : "review_text",
            "up_votes":"source_engagement_count",
            "post_date" : "review_date",
            "post_language" : "review_language",
        }

        required_cols_source = list(column_map.keys())

        # Check id the CSV has any columns missing
        missing_source_cols = [
            col for col in required_cols_source
            if col not in reddit_rv_df.columns
        ]

        if missing_source_cols:
            raise ValueError(
            f"Execution stopped: Missing source columns: {missing_source_cols}"
            )

        reddit_rv_df = reddit_rv_df.rename(columns=column_map)

        # Check if the ID columns in CSV has nulls
        null_check_fields = ["review_id"]

        if reddit_rv_df[null_check_fields].isnull().any().any():
            raise ValueError(
            f"Execution stopped: Execution stopped: 'id' column has blank values."
            )
    
        return reddit_rv_df
    
# Change datatype of review_date column from Str to timestamp
def review_date_type(reddit_rv_df):
    reddit_rv_df["review_date"] = pd.to_datetime(reddit_rv_df["review_date"],format="mixed",dayfirst=True,errors="raise")

    return reddit_rv_df

# Check for duplicate review_id's
def duplicate_record_check(reddit_rv_df):
    if reddit_rv_df["review_id"].duplicated().any():
        raise ValueError("Duplicate review_id found in source data.")

    return reddit_rv_df

# Add missing id columns
def add_missing_id_columns(reddit_rv_df):
    reddit_rv_df["source_restaurant_id"] = 'RDT_SSR'

    reddit_rv_df["source_platform_id"] = 'RED_RWV'

    return reddit_rv_df

# Convert blanks to NULL
def Blank_to_NULL(reddit_rv_df):
    reddit_rv_df = reddit_rv_df.astype(object).where(
    pd.notnull(reddit_rv_df),
    None)

    return reddit_rv_df

# Fix the column sequence to align with DB columns
def column_sequence(reddit_rv_df):
    column_order = [
    "review_id",
    "source_restaurant_id",
    "source_platform_id",
    "review_title",
    "review_text",
    "review_date",
    "review_language",
    "source_engagement_count"
    ]
    
    reddit_rv_df = reddit_rv_df[column_order]
    return reddit_rv_df

# Trigger the above functions
def extract_reddit_reviews(file_path):

    Reddit_reviews = read_reddit_review(file_path)

    Reddit_reviews = validate_columns(Reddit_reviews)

    Reddit_reviews = review_date_type(Reddit_reviews)

    Reddit_reviews = duplicate_record_check(Reddit_reviews)

    Reddit_reviews = add_missing_id_columns(Reddit_reviews)

    Reddit_reviews = Blank_to_NULL(Reddit_reviews)

    Reddit_reviews = column_sequence(Reddit_reviews)

    return Reddit_reviews

Reddit_reviews = extract_reddit_reviews(file_path)

def load_Reddit_reviews(reddit_rv_df):

    connection = connect_postgres()
    cursor = connection.cursor()

    platform_id = reddit_rv_df["source_platform_id"].unique().tolist()

    delete_query = """DELETE FROM review_intelligence_raw.reviews_raw_data WHERE source_platform_id = ANY(%s);"""

    cursor.execute(delete_query, (platform_id,))

    insert_query = """
        INSERT INTO review_intelligence_raw.reviews_raw_data (
            review_id,
            source_restaurant_id,
            source_platform_id,
            review_title,
            review_text,
            review_date,
            review_language,
            source_engagement_count
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)

        ON CONFLICT (review_id)
        DO NOTHING;
        """

    for _, row in reddit_rv_df.iterrows():

        cursor.execute(
            insert_query,
            (
                row["review_id"],
                row["source_restaurant_id"],
                row["source_platform_id"],
                row["review_title"],
                row["review_text"],
                row["review_date"],
                row["review_language"],
                row["source_engagement_count"]
            )
        )

    connection.commit()

    cursor.close()
    connection.close()

    print("Reddit reviews load completed successfully.")
# DB connection and INSERT complete

# Trigger DB raw table load
load_Reddit_reviews(Reddit_reviews)

#### Reddit Reviews Loading complete ###



#print(Reddit_reviews.head(10))