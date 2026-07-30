create table review_intelligence_raw.reviews (
  review_id integer primary key,
  restaurant_id integer,
  platform_id integer,
  restaurant_name text,
  platform_name text,
  platform_type text,
  platform_link text,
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