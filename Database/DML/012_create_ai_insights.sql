create table review_intelligence_ai.ai_insights
(
insight_id integer PRIMARY KEY,
restaurant_name text,
insight_type text,
insight_title text,
insight_text text,
insight_period_start timestamp WITHOUT TIME ZONE,
insight_period_end timestamp WITHOUT TIME ZONE,
created_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
updated_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);