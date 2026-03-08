CREATE DATABASE MediaAnalytics
GO

USE MediaAnalytics
GO


--Sessions
CREATE TABLE Sessions(
	SessionID INT PRIMARY KEY,
	UserID INT,
	SessionDate DATE,
	TrafficSource NVARCHAR(50),
	Device NVARCHAR(50),
	SessionDuration INT,
	PageViews INT,
	Bounce BIT,
	Country NVARCHAR(50)
);


--Content
CREATE TABLE Content(
	ContentID INT PRIMARY KEY,
	Category NVARCHAR(50),
	PublishDate DATE,
	Author NVARCHAR(100)
);

-- PageInteractions
CREATE TABLE PageInteractions(
	InteractionID INT IDENTITY(1,1) PRIMARY KEY,
	SessionID INT,
	ContentID INT,
	TimeSpent INT,
	FOREIGN KEY (SessionID) REFERENCES Sessions(SessionID),
	FOREIGN KEY (ContentID) REFERENCES Content(ContentID)
);

-- AdCampaign
CREATE TABLE AdCampaign (
	CampaignID INT,
	SessionID INT,
	Cost DECIMAL(10,2),
	Revenue DECIMAL(10,2),
	FOREIGN KEY (SessionID) REFERENCES Sessions(SessionID)
);


