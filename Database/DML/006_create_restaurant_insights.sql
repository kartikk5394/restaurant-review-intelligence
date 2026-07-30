create table review_intelligence_ai.restaurant_insights (
  insight_id integer primary key,
  restaurant_id integer,
  insight_type text,
  insight_category text,
  insight_title text,
  insight_text text,
  confidence_score NUMERIC(4,3),
  reviews_analyzed integer,
  created_at timestamp,
  updated_at timestamp
);