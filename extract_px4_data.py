from pyulog import ULog
import pandas as pd
import os
import yaml

# Load config
with open("config/topics.yaml", "r") as f:
    config = yaml.safe_load(f)

ulog_file_path = config["ulog_file_path"]
raw_dir = "output/raw"
processed_dir = "output/processed"
os.makedirs(raw_dir, exist_ok=True)
os.makedirs(processed_dir, exist_ok=True)

# Load ULog
print(f"Loading {ulog_file_path}...")
ulog = ULog(ulog_file_path)

for topic in config["topics"]:
    topic_name = topic["ulog_name"]
    table_name = topic["db_table"]
    fields = topic["fields"]

    msgs = [msg for msg in ulog.data_list if msg.name == topic_name]
    if not msgs:
        print(f"[WARNING] Topic '{topic_name}' not found.")
        continue

    for i, msg in enumerate(msgs):
        # Save raw CSV
        raw_df = pd.DataFrame(msg.data)
        raw_path = os.path.join(raw_dir, f"{topic_name}_{i}.csv")
        raw_df.to_csv(raw_path, index=False)

        # Processed CSV for DB (select only available fields)
        # guard: keep only fields that exist in the raw dataframe
        available_fields = [f for f in fields if f in raw_df.columns]
        processed_df = raw_df[available_fields]
        processed_path = os.path.join(processed_dir, f"{table_name}.csv")
        # if file exists, append without header
        if os.path.exists(processed_path):
            processed_df.to_csv(processed_path, index=False, mode='a', header=False)
        else:
            processed_df.to_csv(processed_path, index=False)
        print(f"[SAVED] Raw: {raw_path}")
        print(f"[SAVED] Processed: {processed_path}")

print("\n✅ Extraction complete. DB-ready CSVs created.")
