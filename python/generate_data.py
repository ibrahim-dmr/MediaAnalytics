import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()

# Content Tablosu
num_content = 2000
categories = ['News', 'Sports', 'Entertainment', 'Tech', 'Health', 'Finance']
content_data = []

for i in range(1, num_content + 1):
    content_data.append({
        'ContentID': i,
        'Category': random.choice(categories),
        'PublishDate': fake.date_between(start_date = '-1y', end_date = 'today'),
        'Author': fake.name()      
    })

df_content = pd.DataFrame(content_data)
df_content.to_csv('content.csv', index = False)

# Sessions Tablosu
num_sessions = 10000
traffic_sources = ['Organic', 'Direct', 'Referral', 'Social', 'Email']
devices = ['Desktop', 'Mobile', 'Tablet']
countries = ['Turkey', 'Germany', 'USA', 'France']

sessions_data = []

for i in range(1, num_sessions + 1):
    sessions_data.append({
        'SessionID': i,
        'UserID': random.randint(1, 5000),
        'SessionDate': fake.date_between(start_date='-1y', end_date='today'),
        'TrafficSource': random.choice(traffic_sources),
        'Device': random.choice(devices),
        'SessionDuration': random.randint(30, 3600),
        'PageViews': random.randint(1, 15),
        'Bounce': random.choice([0, 1]),
        'Country': random.choice(countries)
    })

df_sessions = pd.DataFrame(sessions_data)
df_sessions.to_csv('sessions.csv', index = False)


# PageInteractions Tablosu
num_interactions = 15000
interactions_data = []

for i in range(1, num_interactions + 1):
    interactions_data.append({
        'SessionID': random.randint(1, num_sessions),
        'ContentID': random.randint(1, num_content),
        'TimeSpent': random.randint(5, 600)  # seconds
    })

df_interactions = pd.DataFrame(interactions_data)
df_interactions.to_csv('page_interactions.csv', index = False)


# AdCampaign Tablosu
num_campaigns = 5000
campaigns_data = []

for i in range(1, num_campaigns+1):
    campaigns_data.append({
        'CampaignID': random.randint(1, 100),
        'SessionID': random.randint(1, num_sessions),
        'Cost': round(random.uniform(1, 100),2),
        'Revenue': round(random.uniform(1, 500),2)
    })

df_campaigns = pd.DataFrame(campaigns_data)
df_campaigns.to_csv('ad_campaigns.csv', index = False)

print('CSV files created successfully!')