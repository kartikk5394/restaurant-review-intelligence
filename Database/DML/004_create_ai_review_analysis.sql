create table review_intelligence_ai.ai_review_analysis (
  analysis_id integer primary key,
  review_id integer,
  sentiment text,
  sentiment_score NUMERIC(4,3),
  emotion text,
  summary text,
  AI_Model text,
  created_at timestamp,
  updated_at timestamp
);