--select * from review_intelligence_stage.restaurants_mapping
INSERT INTO
	REVIEW_INTELLIGENCE_STAGE.RESTAURANTS_MAPPING (
		RESTAURANT_ID,
		RESTAURANT_SOURCE_ID,
		RESTAURANT_NAME,
		CATEGORY,
		PREFERENCE,
		RESTAURANT_ADDRESS,
		CITY,
		OWNER_NAME,
		OPENING_HOURS,
		CONTACT_NO,
		CREATED_AT,
		UPDATED_AT
	)
VALUES
	(
		1,
		'GOOGLE_SSR_001',
		'Spice Star Restaurant',
		'Restaurant',
		'Pure Veg',
		'Outlet No : 167, Ram Nagar, Kothrud',
		'Pune',
		'Mangesh Patil',
		'11 AM - 11 PM',
		'+91 987####356',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	),
	(
		1,
		'ZOM_SSR_001',
		'Spice Star Restaurant',
		'Restaurant',
		'Pure Veg',
		'Outlet No : 167, Ram Nagar, Kothrud',
		'Pune',
		'Mangesh Patil',
		'11 AM - 11 PM',
		'+91 987####356',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	),
	(
		1,
		'SWI_SSR_001',
		'Spice Star Restaurant',
		'Restaurant',
		'Pure Veg',
		'Outlet No : 167, Ram Nagar, Kothrud',
		'Pune',
		'Mangesh Patil',
		'11 AM - 11 PM',
		'+91 987####356',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	),
	(
		1,
		'RDT_SSR',
		'Spice Star Restaurant',
		'Restaurant',
		'Pure Veg',
		'Outlet No : 167, Ram Nagar, Kothrud',
		'Pune',
		'Mangesh Patil',
		'11 AM - 11 PM',
		'+91 987####356',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	)