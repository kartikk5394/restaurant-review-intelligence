create table review_intelligence_raw.restaurants
(
restaurant_id integer PRIMARY KEY,
restaurant_name text,
category text,
preference text,
address text,
city text,
owner_name text,
opening_hours text,
contact_no text,
created_at timestamp,
updated_at timestamp
);