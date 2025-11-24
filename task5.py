
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Load Dataset ---
# Replace with your actual file path if needed
df = pd.read_csv(r"C:\Users\Asus\Downloads\US_Accidents_March23.csv")
print("✅ Dataset Loaded Successfully!")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1], "\n")

# --- Preview Data ---
print("🔹 First 5 Rows:")
print(df.head(), "\n")

# --- Basic Information ---
print("🔹 Dataset Info:")
print(df.info(), "\n")

# --- Check Missing Values ---
print("🔹 Missing Values:")
print(df.isnull().sum().sort_values(ascending=False).head(10), "\n")

# --- Select Relevant Columns ---
columns = [
    'Severity', 'Start_Time', 'Weather_Condition', 'Temperature(F)',
    'Visibility(mi)', 'Humidity(%)', 'Pressure(in)', 'Wind_Speed(mph)',
    'Sunrise_Sunset', 'Start_Lat', 'Start_Lng'
]

# Keep only relevant columns and drop rows with missing data
df = df[columns].dropna()

# --- Convert Time Column ---
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
df.dropna(subset=['Start_Time'], inplace=True)

# Create new time-related columns
df['Hour'] = df['Start_Time'].dt.hour
df['Month'] = df['Start_Time'].dt.month_name()
df['DayOfWeek'] = df['Start_Time'].dt.day_name()

print("✅ Data Preprocessing Completed!\n")

# --- 1️⃣ Accident Severity Distribution ---
plt.figure(figsize=(6, 4))
sns.countplot(x='Severity', data=df, palette='coolwarm')
plt.title('Accident Severity Distribution')
plt.xlabel('Severity Level')
plt.ylabel('Count')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# --- 2️⃣ Accidents by Hour of Day ---
plt.figure(figsize=(8, 4))
sns.countplot(x='Hour', data=df, palette='viridis')
plt.title('Accidents by Hour of the Day')
plt.xlabel('Hour of Day')
plt.ylabel('Count')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# --- 3️⃣ Accidents by Weather Condition (Top 10) ---
plt.figure(figsize=(10, 5))
top_weather = df['Weather_Condition'].value_counts().head(10)
sns.barplot(x=top_weather.values, y=top_weather.index, palette='flare')
plt.title('Top 10 Weather Conditions Causing Accidents')
plt.xlabel('Number of Accidents')
plt.ylabel('Weather Condition')
plt.show()

# --- 4️⃣ Accidents by Day of the Week ---
plt.figure(figsize=(8, 4))
sns.countplot(
    x='DayOfWeek',
    data=df,
    order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],
    palette='cubehelix'
)
plt.title('Accidents by Day of the Week')
plt.xlabel('Day of Week')
plt.ylabel('Count')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# --- 5️⃣ Accident Hotspots (Latitude vs Longitude) ---
plt.figure(figsize=(8, 6))
plt.scatter(df['Start_Lng'], df['Start_Lat'], alpha=0.02, s=5, color='red')
plt.title('Accident Hotspots Across the US (March Data)')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

print("✅ Traffic Accident Analysis & Visualization Completed Successfully!")
