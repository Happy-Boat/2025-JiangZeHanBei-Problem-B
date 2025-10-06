import pandas as pd

def calculate_stock_correlation(rank1, rank2):
    df = pd.read_csv("hs300_constituent_stocks_predict.csv")
    stock1_data = df[df['pred'] == rank1]
    stock2_data = df[df['pred'] == rank2]
    merged_df = pd.merge(stock1_data, stock2_data, on='交易日期', suffixes=('_1', '_2'))
    correlation = merged_df['收盘价_1'].corr(merged_df['收盘价_2'])
    return correlation

start = '2007-01-01'
end = '2025-01-01'
file_path = "hs300_constituent_stocks.csv"
Df = pd.read_csv(file_path)
stock_codes = Df['股票代码'].head(300).tolist()



