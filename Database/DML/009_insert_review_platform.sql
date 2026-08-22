--select * from review_intelligence_stage.review_platform_mapping

--truncate table review_intelligence_stage.review_platform_mapping


INSERT INTO
	review_intelligence_stage.review_platform_mapping (
		platform_id,
		platform_source_id,
		platform_name,
		platform_type,
		platform_link,
		CREATED_AT,
		UPDATED_AT
	)
VALUES
	(
		1,
		'GGL_RVW',
		'Google',
		'General Web',
		'www.google.com',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	),
	(
		2,
		'ZOM_RVW',
		'Zomato',
		'General Web',
		'www.zomato.com',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	),
	(
		3,
		'SWI_RWV',
		'Swiggy',
		'General Web',
		'www.swiggy.com',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	),
	(
		4,
		'RED_RWV',
		'Reddit',
		'General Web',
		'www.reddit.com',
		CURRENT_TIMESTAMP,
		CURRENT_TIMESTAMP
	)
	