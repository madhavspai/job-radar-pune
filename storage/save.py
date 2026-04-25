# storage/save.py

import pandas as pd
import os


def save_to_csv(jobs, filepath):
    """
    Takes a list of job dictionaries and saves them to a CSV file.
    If the file already exists, new jobs are appended (no duplicates by link).
    """
    if not jobs:
        print("No jobs to save.")
        return

    new_df = pd.DataFrame(jobs)

    # If file already exists, append and remove duplicates
    if os.path.exists(filepath):
        existing_df = pd.read_csv(filepath)
        combined_df = pd.concat([existing_df, new_df], ignore_index=True)
        combined_df.drop_duplicates(subset=["link"], inplace=True)
        combined_df.to_csv(filepath, index=False)
        print(f"💾 Updated {filepath} — {len(combined_df)} total unique jobs")
    else:
        new_df.to_csv(filepath, index=False)
        print(f"💾 Created {filepath} — {len(new_df)} jobs saved")