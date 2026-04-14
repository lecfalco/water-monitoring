import sqlite3
import numpy as np
import random
from datetime import datetime, timedelta

# ── STEP 1: Create database and insert 200 daily samples ──────────────────
conn = sqlite3.connect("water_quality.db")
cursor = conn.cursor()

# UPGRADE: Added 'Timestamp' to match project requirements
cursor.execute("""
    CREATE TABLE IF NOT EXISTS samples (
        SampleID     INTEGER,
        Timestamp    TEXT,
        Location     TEXT,
        pH           REAL,
        Chlorine     REAL,
        Contaminants REAL
    )
""")
cursor.execute("DELETE FROM samples") # Clear old data for a fresh run

locations = ["Zone-A", "Zone-B", "Zone-C"]
base_time = datetime.now()

# Generate 200 samples
for i in range(1, 201):
    # Create a unique timestamp for each sample (every 5 minutes)
    sample_time = (base_time - timedelta(minutes=5*i)).strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute("INSERT INTO samples VALUES (?, ?, ?, ?, ?, ?)", (
        i,
        sample_time,
        random.choice(locations),
        round(random.uniform(6.0, 9.2), 2),   
        round(random.uniform(0.2, 4.5), 2),
        round(random.uniform(0.0, 12.0), 3)
    ))

conn.commit()
print("✅ 200 samples with timestamps added to database.\n")


# ── STEP 2: Fetch data and build 2D Arrays ──────────────────────
cursor.execute("SELECT * FROM samples")
samples = cursor.fetchall() 
conn.close()

# UPGRADE: Separate the text data (ID, Time, Location) from the numerical data.
# This creates a pure "2D NumPy Array" for the math, making it blazing fast.
numerical_data = np.array([[row[3], row[4], row[5]] for row in samples])

# Slicing the 2D array into individual columns for easy reading
ph_values = numerical_data[:, 0]
chlorine_vals = numerical_data[:, 1]
contam_vals = numerical_data[:, 2]


# ── STEP 3: Basic Analysis & Sorting (Unsafe pH) ────────────────
print("🚨 --- Unsafe pH Samples (Outside 6.5 - 8.5) ---")
unsafe_count = 0

for row in samples:
    sample_id, timestamp, location, pH, chlorine, contaminants = row
    if pH < 6.5 or pH > 8.5:
        unsafe_count += 1
        # Only printing the first 5 to avoid flooding the presentation screen
        if unsafe_count <= 5: 
            print(f"  ID {sample_id} | {timestamp} | {location} | pH = {pH}")

if unsafe_count > 5:
    print(f"  ...and {unsafe_count - 5} more.")
print(f"Total unsafe pH samples: {unsafe_count}\n")


# ── STEP 4: Calculate Stats ONCE (The Performance Fix) ──────────
# UPGRADE: We calculate the mean and standard deviation HERE, outside the loop.
mean_ph = np.mean(ph_values)
std_ph = np.std(ph_values)

mean_cl = np.mean(chlorine_vals)
std_cl = np.std(chlorine_vals)

mean_contam = np.mean(contam_vals)
std_contam = np.std(contam_vals)

print("📊 --- Daily Averages ---")
print(f"  pH           : {mean_ph:.2f}")
print(f"  Chlorine     : {mean_cl:.2f} mg/L")
print(f"  Contaminants : {mean_contam:.3f} ppm\n")


# ── STEP 5: Flag anomalies (> 2 Standard Deviations) ────────────
print("⚠️ --- Flagged Anomalies (Requires Investigation) ---")
flagged_count = 0

for row in samples:
    sample_id, timestamp, location, pH, chlorine, contaminants = row

    # Check if the specific value is further away from the mean than 2x the standard deviation
    ph_flag  = abs(pH - mean_ph) > (2 * std_ph)
    cl_flag  = abs(chlorine - mean_cl) > (2 * std_cl)
    con_flag = abs(contaminants - mean_contam) > (2 * std_contam)

    if ph_flag or cl_flag or con_flag:
        flagged_count += 1
        if flagged_count <= 5:
            print(f"  ID {sample_id} | {location} | pH={pH}, Cl={chlorine}, Cont={contaminants}")

if flagged_count > 5:
    print(f"  ...and {flagged_count - 5} more.")
print(f"Total anomalies flagged: {flagged_count}")