/* 
Top 10 Content by Views
Purpose:
Identify the most viewed content pieces on the platform
*/

SELECT TOP 10 
    c.ContentID,
    c.Category,
    COUNT(pi_.SessionID) AS Views
FROM Content c
JOIN PageInteractions pi_ 
    ON c.ContentID = pi_.ContentID
GROUP BY c.ContentID, c.Category
ORDER BY Views DESC;



/*
Traffic Source Performance
Purpose:
Analyze traffic sources by number of sessions, engagement and page views
*/

SELECT 
	TrafficSource,
	COUNT(SessionID) AS Sessions,
	AVG(SessionDuration) AS AvgSessionDuration,
	SUM(PageViews) AS TotalPageViews
FROM Sessions
GROUP BY TrafficSource
ORDER BY Sessions DESC;



/*
Bounce Rate by Country
Purpose:
Measure user engagement quality by country
*/

SELECT 
    Country,
    COUNT(*) AS TotalSessions,
    SUM(CAST(Bounce AS INT)) AS BouncedSessions,
    CAST(SUM(CAST(Bounce AS INT)) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS BounceRate
FROM Sessions
GROUP BY Country
ORDER BY BounceRate DESC;



/*
Most Profitable Ad Campaigns
Purpose:
Identify advertising campaigns with the highest profitability
*/

SELECT 
	CampaignID,
	SUM(Revenue) AS TotalRevenue,
	SUM(Cost) AS TotalCost,
	SUM(Revenue) - SUM(Cost) AS Profit
FROM AdCampaign
GROUP BY CampaignID
ORDER BY Profit DESC;