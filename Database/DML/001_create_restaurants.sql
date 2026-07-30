create table review_intelligence_stage.restaurants
(
restaurant_id integer PRIMARY KEY,
restaurant_source_id text,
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