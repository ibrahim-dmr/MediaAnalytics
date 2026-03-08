import pandas as pd
import pyodbc

# ------------------------------
# SQL Server Bağlantısı
# ------------------------------
conn = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-1S9JVHS;"
    "Database=MediaAnalytics;"
    "Trusted_Connection=yes;"
)
cursor = conn.cursor()

# KRİTİK: Tabloları temizleme (Primary Key hatasını önlemek için)
# Önce bağımlı tabloları, sonra ana tabloları siliyoruz.
print("Tablolar temizleniyor...")
cursor.execute("DELETE FROM Content")
cursor.execute("DELETE FROM Sessions")
cursor.execute("DELETE FROM PageInteractions")
cursor.execute("DELETE FROM AdCampaign")
conn.commit()

# ------------------------------
# 1️⃣ Sessions
# ------------------------------
#.where(pd.notnull, None): Eğer CSV dosyasında boş bir hücre varsa, Pandas bunu NaN yapar. SQL NaN tanımaz, None (yani NULL) bekler. Bu satır bu dönüşümü sağlar.
df_sessions = pd.read_csv(r"C:\Temp\sessions.csv").where(pd.notnull, None)
for _, row in df_sessions.iterrows():
    cursor.execute("""
        INSERT INTO Sessions (SessionID, UserID, SessionDate, TrafficSource, Device, SessionDuration, PageViews, Bounce, Country)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        int(row['SessionID']), 
        int(row['UserID']),
        str(row['SessionDate']), 
        str(row['TrafficSource']), 
        str(row['Device']),
        int(row['SessionDuration']),
        int(row['PageViews']),
        int(row['Bounce']),
        str(row['Country'])
        # Pandas otomatik tip atayabilir, bazen float okuyup integer alanına yazmaya çalışırsın → hata
        # Explicit type conversion
    )
conn.commit()
print("Sessions inserted successfully!")

# ------------------------------
# 2️⃣ Content
# ------------------------------
df_content = pd.read_csv(r"C:\Temp\content.csv").where(pd.notnull, None)
for _, row in df_content.iterrows():
    cursor.execute("""
        INSERT INTO Content (ContentID, Category, PublishDate, Author)
        VALUES (?, ?, ?, ?)""",
        int(row['ContentID']), 
        str(row['Category']), 
        str(row['PublishDate']),
        str(row['Author'])
    )
conn.commit()
print("Content inserted successfully!")

# ------------------------------
# PageInteractions
# ------------------------------
df_interactions = pd.read_csv(r"C:\Temp\page_interactions.csv").where(pd.notnull, None)
for _, row in df_interactions.iterrows():
    # Sayısal değerleri int() veya float() ile sarmaladık
    cursor.execute("""
        INSERT INTO PageInteractions (SessionID, ContentID, TimeSpent)
        VALUES (?, ?, ?)""",
        int(row['SessionID']), int(row['ContentID']), int(row['TimeSpent'])
    )
conn.commit()
print("PageInteractions inserted successfully!")

# ------------------------------
# 4️⃣ AdCampaign
# ------------------------------
df_campaign = pd.read_csv(r"C:\Temp\ad_campaigns.csv").where(pd.notnull, None)
for _, row in df_campaign.iterrows():
    cursor.execute("""
        INSERT INTO AdCampaign (CampaignID, SessionID, Cost, Revenue)
        VALUES (?, ?, ?, ?)""",
        int(row['CampaignID']), int(row['SessionID']), float(row['Cost']), float(row['Revenue'])
    )
conn.commit()
print("AdCampaign inserted successfully!")

cursor.close()
conn.close()
print("Tüm veriler başarıyla SQL Server'a aktarıldı!")