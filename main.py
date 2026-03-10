# main.py Marketing Pipeline 

import pandas as pd
import os
import logging

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

def extract(data_dir: str = 'data') -> dict:
    """Extract data from a CSV file."""
    os.makedirs(data_dir, exist_ok=True)
    logger.info("Extract: Loading Data...")
    table = {}
    filepath = os.path.join(data_dir, 'marketing_performance_2023_2025.csv')
    try:
        table['marketing'] = pd.read_csv(filepath)
        logger.info(f"Dataset loaded: {len(table['marketing'])} rows")
    except FileNotFoundError:
        logger.error(f"File not found: {filepath}")
        raise
    except pd.errors.EmptyDataError:
        logger.error(f"File is empty: {filepath}")
        raise

    except Exception as e:
        logger.exception(f"Unexpected error during extract: {e}")
        raise

    return table

def transform(table: dict) -> pd.DataFrame:
    """Transform data."""
    logger.info("Transform: Cleaning Data...")
    try:
        df = table['marketing'].copy()

    #Handle Duplicates Values 
        #print(f"    Duplicates Values: {df.duplicated().sum()}")
        df_cleaning = df.drop_duplicates()

    #Handle Nulls Values 
        #print(f"    Nulls Values: {df_cleaning.isna().sum().sum()}")
    #If null values > 5% of the column drop the column
        #df_cleaning = df_cleaning.dropna()

    #If null values < 5% of the column
        df_cleaning["Impressions"] = df_cleaning["Impressions"].fillna(df_cleaning["Impressions"].median())
        df_cleaning["Clicks"] = df_cleaning["Clicks"].fillna(df_cleaning["Clicks"].median())
        df_cleaning["Conversions"] = df_cleaning["Conversions"].fillna(0)
        df_cleaning["Video_Views"] = df_cleaning["Video_Views"].fillna(0)

    #Standardize Columns
        df_cleaning['Channel'] = df_cleaning['Channel'].str.title().str.strip()
        df_cleaning['Data_Source'] = df_cleaning['Data_Source'].str.title().str.strip()
        df_cleaning['Campaign'] = df_cleaning['Campaign'].str.title().str.strip()
        df_cleaning['Ad_Set'] = df_cleaning['Ad_Set'].str.title().str.strip()
        df_cleaning['Date'] = pd.to_datetime(df_cleaning['Date'])
        df_cleaning['Spend'] = df_cleaning['Spend'].astype(float)
        df_cleaning['Impressions'] = df_cleaning['Impressions'].astype(int)
        df_cleaning['Clicks'] = df_cleaning['Clicks'].astype(int)
        df_cleaning['Conversions'] = df_cleaning['Conversions'].astype(int)
        df_cleaning['Video_Views'] = df_cleaning['Video_Views'].astype(int)
        
    #Validations
        df_cleaning.loc[df_cleaning["Clicks"] > df_cleaning["Impressions"], "Clicks"] = df_cleaning["Impressions"]
        df_cleaning.loc[df_cleaning["Conversions"] > df_cleaning["Clicks"], "Conversions"] = df_cleaning["Clicks"]
        df_cleaning.loc[df_cleaning["Spend"] < 0, "Spend"] = abs(df_cleaning["Spend"])

        assert (df_cleaning["Clicks"] <= df_cleaning["Impressions"]).all()
        assert (df_cleaning["Conversions"] <= df_cleaning["Clicks"]).all()
        assert (df_cleaning["Spend"] >= 0).all()

    #Metrics
        df_cleaning['CPM'] = df_cleaning['Spend'] / df_cleaning['Impressions'] * 1000
        df_cleaning['CTR'] = (df_cleaning['Clicks'] / df_cleaning['Impressions']) * 100
        df_cleaning['CPC'] = df_cleaning['Spend'] / df_cleaning['Clicks']
        df_cleaning['Conversion_Rate'] = (df_cleaning['Conversions'] / df_cleaning['Clicks']) * 100

        #print(f"    Mean CPM: {df_cleaning['CPM'].mean():.2f}K")
        #print(f"    Mean CTR: {df_cleaning['CTR'].mean():.2f}%")
        #print(f"    Mean CPC: {df_cleaning['CPC'].mean():.2f}K")
        #print(f"    Mean Conversion Rate: {df_cleaning['Conversion_Rate'].mean():.2f}%")

    #Drop columns to calculate metrics in BI Tools (More Efficient)
        df_cleaning = df_cleaning.drop(columns=['CPM', 'CTR', 'CPC', 'Conversion_Rate'])

        logger.info(f"Dataset cleaned: {len(df_cleaning)} rows")

        return df_cleaning
    
    except KeyError as e:
        logger.error(f"Missing expected column: {e}")
        raise

    except AssertionError:
        logger.error("Data validation failed")
        raise

    except Exception as e:
        logger.exception(f"Unexpected error during transform: {e}")
        raise

def load(df_cleaned : pd.DataFrame, output_dir : str = 'output'):
    """Load data to a CSV file."""
    os.makedirs(output_dir, exist_ok=True)

    logger.info("Load: Saving Data...")
    df_cleaned.to_csv(f'{output_dir}/marketing_clean.csv', index=False)
    df_cleaned.to_parquet(f'{output_dir}/marketing_clean.parquet', index=False)
    
    csv_size = os.path.getsize(f'{output_dir}/marketing_clean.csv') / 1024
    parquet_size = os.path.getsize(f'{output_dir}/marketing_clean.parquet') / 1024

    logger.info(f"Dataset csv saved: {csv_size:.1f} KB")
    logger.info(f"Dataset parquet saved: {parquet_size:.1f} KB")

    #print(f"    Parquet is {csv_size/parquet_size:.1f}x smaller than CSV")


def main():
    logger.info("ETL Process Started")
    table = extract('data')
    df_cleaned = transform(table)
    load(df_cleaned)
    logger.info("ETL Process Completed")

if __name__ == '__main__':
    main()