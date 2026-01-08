import pandas as pd
from functools import lru_cache


@lru_cache(maxsize=1)
def load_data():
    """Load data từ CSV file với caching để tránh đọc file nhiều lần"""
    df = pd.read_csv('demo/data/btc_data.csv')
    df['open_time'] = pd.to_datetime(df['open_time'], unit='us')
    df['close_time'] = pd.to_datetime(df['close_time'], unit='us')
    return df


def get_data_stats(df):
    """Lấy min/max stats của data"""
    return {
        'open_min': float(df['open'].min()),
        'open_max': float(df['open'].max()),
        'high_min': float(df['high'].min()),
        'high_max': float(df['high'].max()),
        'low_min': float(df['low'].min()),
        'low_max': float(df['low'].max()),
        'close_min': float(df['close'].min()),
        'close_max': float(df['close'].max()),
        'volume_min': float(df['volume'].min()),
        'volume_max': float(df['volume'].max()),
    }


def apply_filters(df, filters):
    """Apply tất cả filters vào dataframe"""
    df_filtered = df.copy()

    # Search query
    search_query = filters.get('search', '')
    if search_query:
        df_filtered = df_filtered[
            df_filtered.astype(str).apply(lambda x: x.str.contains(search_query, case=False, na=False)).any(axis=1)
        ]

    # Numeric filters
    numeric_filters = [
        ('open_min', 'open', '>='),
        ('open_max', 'open', '<='),
        ('high_min', 'high', '>='),
        ('high_max', 'high', '<='),
        ('low_min', 'low', '>='),
        ('low_max', 'low', '<='),
        ('close_min', 'close', '>='),
        ('close_max', 'close', '<='),
        ('volume_min', 'volume', '>='),
        ('volume_max', 'volume', '<='),
    ]

    for filter_key, column, operator in numeric_filters:
        value = filters.get(filter_key, '')
        if value:
            float_value = float(value)
            if operator == '>=':
                df_filtered = df_filtered[df_filtered[column] >= float_value]
            else:  # '<='
                df_filtered = df_filtered[df_filtered[column] <= float_value]

    return df_filtered
