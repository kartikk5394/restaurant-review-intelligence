create table review_intelligence_raw.reviews (
  review_id integer primary key,
  source_restaurant_id integer,
  source_platform_id integer,
  review_title text,
  review_text text,
  review_date timestamp,
  rating_original NUMERIC(3,2),
  rating_scale integer,
  review_URL text,
  review_language text,
  created_at timestamp,
  updated_at timestamp
);