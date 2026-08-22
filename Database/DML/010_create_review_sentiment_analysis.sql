create table review_intelligence_ai.review_sentiment_analysis
(
review_id text PRIMARY KEY,
sentiment text,
  sentiment_score Numeric(3,2),
  confidence_score Numeric(3,2),
  review_summary text,
  created_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);