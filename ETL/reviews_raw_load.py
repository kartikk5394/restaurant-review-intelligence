# For handling CSV files
import pandas as pd

# For connecting to PostgreSQL
import psycopg2
from sqlalchemy import create_engine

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

def duplicate_record_check(google_rv_df):
    if google_rv_df["review_id"].duplicated().any():
        raise ValueError("Duplicate review_id found in source data.")

    return google_rv_df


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


    return google_reviews

google_reviews = extract_google_reviews(file_path)

#print(google_reviews.dtypes)
print(google_reviews.head(10))
#print(google_reviews.shape)
#print(google_reviews.columns.tolist())