# ingestion.py

import pandas as pd
from config import LOG_FILE_PATH

def ingest_logs():
    df = pd.read_csv(LOG_FILE_PATH)
    return df