create table review_intelligence_ai.ai_review_aspect (
   aspect_id integer primary key,
  review_id integer,
  aspect text,
  aspect_sentiment text,
  aspect_sentiment_score NUMERIC(4,3),
  Evidence text,
  created_at timestamp,
  updated_at timestamp
);