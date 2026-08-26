import os
import pandas as pd
import psycopg2

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field
from typing import Literal


load_dotenv()


client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


class SentimentResult(BaseModel):
    sentiment: Literal["Positive", "Neutral", "Negative"]
    sentiment_score: float = Field(ge=-1.0, le=1.0)
    confidence_score: float = Field(ge=0.0, le=1.0)
    review_summary: str


def analyze_sentiment(review_text):

    response = client.responses.parse(
        model="gpt-5.4-nano",
        input=[
            {
                "role": "system",
                "content": """
You are analyzing reviews posted by people for a restaurant on different platforms. Reviews can be for an in-person visit or review posted on an food ordering platform, Or conversational platform like Reddit

Classify the overall sentiment of the review. Understand the reviewer's experience regarding food, Ambience, seating, packaging, or any other operational thing

Sentiment classification guidance:

Positive:
The review is clearly favorable overall, with positive experiences
meaningfully outweighing negative or neutral observations.

Neutral:
The review is mixed, balanced, average, lukewarm.
Use Neutral when positive and negative signals coexist and neither side
clearly dominates.

Negative:
The review is clearly unfavorable overall, with complaints or dissatisfaction
meaningfully outweighing positive or neutral observations.

sentiment_score:
- sentiment < +0.10 = negative
- +0.11 to +0.30 = neutral / balanced
- +0.31 to +1.00 = positive

confidence_score:
- 0.00 means very uncertain
- 1.00 means very confident

review_summary:
- Start the summary with "The reviewer".
- Summarize only the most important customer experience points.
- Maximum 12 words.
- Do not rewrite the entire review.
- Do not include unnecessary context, order history, occasion, or background.
- Focus on the main food, service, delivery, value, ambience, or experience signals.
- Use only information explicitly stated in the review.
- Do not replace a customer's description with a different meaning.
- Preserve an important contrasting point when necessary.
- Ignore repeated or duplicate statements.
- Use short, direct wording.
"""
            },
            {
                "role": "user",
                "content": review_text
            }
        ],
        text_format=SentimentResult
    )

    return response.output_parsed


def load_sentiment_results(df, conn):

    insert_query = """
    INSERT INTO review_intelligence_ai.review_sentiment_analysis
    (
        review_id,
        sentiment,
        sentiment_score,
        confidence_score,
        review_summary
    )
    VALUES (%s, %s, %s, %s, %s)
    ON CONFLICT (review_id) DO NOTHING;
    """

    cursor = conn.cursor()

    try:

        successful_df = df[df["status"] == "Success"]

        for index, row in successful_df.iterrows():

            cursor.execute(
                insert_query,
                (
                    row["review_id"],
                    row["sentiment"],
                    row["sentiment_score"],
                    row["confidence_score"],
                    row["review_summary"]
                )
            )

        conn.commit()

        print(
            f"{len(successful_df)} sentiment records loaded successfully."
        )

    except Exception as e:

        conn.rollback()

        print(f"Database load failed: {e}")

        raise

    finally:

        cursor.close()


conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)


query = """
SELECT
    r.review_id,
    r.platform_name,
    r.review_text
FROM review_intelligence_transformed.vw_reviews r
LEFT JOIN review_intelligence_ai.review_sentiment_analysis s
    ON r.review_id = s.review_id
WHERE r.review_text IS NOT NULL
  AND TRIM(r.review_text) <> ''
  AND s.review_id IS NULL
ORDER BY
    r.platform_name,
    r.review_id;
"""


test_reviews = pd.read_sql(
    query,
    conn
)


results = []


for index, row in test_reviews.iterrows():

    try:

        result = analyze_sentiment(
            row["review_text"]
        )

        results.append(
            {
                "review_id": row["review_id"],
                "platform_name": row["platform_name"],
                "review_text": row["review_text"],
                "sentiment": result.sentiment,
                "sentiment_score": result.sentiment_score,
                "confidence_score": result.confidence_score,
                "review_summary": result.review_summary,
                "status": "Success"
            }
        )

        print(
            f"{index + 1}/{len(test_reviews)} processed - "
            f"{row['review_id']}"
        )

    except Exception as e:

        results.append(
            {
                "review_id": row["review_id"],
                "platform_name": row["platform_name"],
                "review_text": row["review_text"],
                "sentiment": None,
                "sentiment_score": None,
                "confidence_score": None,
                "review_summary": None,
                "status": f"Error: {e}"
            }
        )

        print(
            f"{index + 1}/{len(test_reviews)} FAILED - "
            f"{row['review_id']} - {e}"
        )


df_results = pd.DataFrame(results)


df_results.to_excel(
    "C:/Users/karti/OneDrive/Documents/Internal Projects/Restaurant Review Intelligence/Validation/sentiment_test_results.xlsx",
    index=False
)


print("Sentiment results exported successfully.")


load_sentiment_results(
    df_results,
    conn
)


conn.close()