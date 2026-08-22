create table review_intelligence_stage.restaurants_mapping
(
restaurant_id text PRIMARY KEY,
restaurant_source_id text PRIMARY KEY,
restaurant_name text,
category text,
preference text,
restaurant_address text,
city text,
owner_name text,
opening_hours text,
contact_no text,
created_at timestamp,
updated_at timestamp
);