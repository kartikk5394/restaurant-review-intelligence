create table review_intelligence_ai.review_aspect_analysis
(
review_aspect_id integer PRIMARY KEY,
review_id text NOT NULL,
aspect_category text,
aspect_name text,
aspect_sentiment text,
confidence_score Numeric(3,2),
created_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
updated_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);