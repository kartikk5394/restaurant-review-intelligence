create table review_intelligence_stage.review_platform_mapping
(
platform_id text PRIMARY KEY,
platform_source_id text,
  platform_name text,
  platform_type text,
  platform_link text,
  created_at timestamp,
  updated_at timestamp
);