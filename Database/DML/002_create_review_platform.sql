create table review_intelligence_raw.review_platform
(
platform_id integer PRIMARY KEY,
  platform_name text,
  platform_type text,
  platform_link text,
  created_at timestamp,
  updated_at timestamp
);