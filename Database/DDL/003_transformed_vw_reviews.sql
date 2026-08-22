create or replace view review_intelligence_transformed.vw_reviews as
SELECT
	RW.REVIEW_ID,
	RW.SOURCE_RESTAURANT_ID,
	RW.SOURCE_PLATFORM_ID,
	RM.restaurant_name,
	RM.preference as restaurant_type,
	RM.city,
	PM.platform_name,
	RW.REVIEW_TITLE,
	RW.REVIEW_TEXT,
	RW.REVIEW_DATE,
	RW.RATING_ORIGINAL,
	RW.RATING_SCALE,
	RW.REVIEW_URL,
	RW.REVIEW_LANGUAGE,
	RW.SOURCE_ENGAGEMENT_COUNT
FROM
	REVIEW_INTELLIGENCE_RAW.REVIEWS_RAW_DATA RW
LEFT JOIN review_intelligence_stage.restaurants_mapping RM
ON RW.SOURCE_RESTAURANT_ID = RM.RESTAURANT_SOURCE_ID
LEFT JOIN review_intelligence_stage.review_platform_mapping PM
ON RW.SOURCE_PLATFORM_ID = PM.PLATFORM_SOURCE_ID