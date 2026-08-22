--drop table review_intelligence_raw.reviews_raw_data

create table review_intelligence_raw.reviews_raw_data (
  review_id text primary key,
  source_restaurant_id text,
  source_platform_id text,
  review_title text,
  review_text text,
  review_date timestamp,
  rating_original NUMERIC(3,2),
  rating_scale integer,
  review_URL text,
  review_language text,
  created_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at timestamp WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  source_engagement_count integer
);