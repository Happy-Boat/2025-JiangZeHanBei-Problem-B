import pandas as pd

try:
    # 读取预测数据文件
    predict_df = pd.read_csv('hs300_constituent_stocks_predict.csv')
    print(predict_df)

    # 找到 pred 列最大的那一行的 code
    max_pred_row = predict_df.loc[predict_df['pred'].idxmax()]
    target_code = max_pred_row['code']
    print(target_code)

    # 读取股票数据文件
    stock_df = pd.read_csv('hs300_constituent_stocks.csv')
    print(stock_df)

    # 筛选出 21 年到 23 年的数据
    columns_21_to_23 = [col for col in stock_df.columns if '2021' in col or '2022' in col or '2023' in col]
    print(columns_21_to_23)
    # 找到目标股票的相关数据
    target_stock_data = stock_df[stock_df['股票代码'] == target_code][columns_21_to_23].values.flatten()
    print(target_stock_data)
    # 计算相关系数并找到最小相关系数的股票
    min_corr = 1
    min_corr_code = None
    for index, row in stock_df.iterrows():
        if row['股票代码'] != target_code:
            current_stock_data = row[columns_21_to_23].values.flatten()
            corr = pd.Series(target_stock_data).corr(pd.Series(current_stock_data))
            if corr < min_corr:
                min_corr = corr
                min_corr_code = row['股票代码']

    # 输出结果
    print("与目标股票相关系数最小的股票编号是:", min_corr_code)

except FileNotFoundError:
    print("错误: 文件未找到，请确保文件存在于当前目录中。")
except KeyError:
    print("错误: 文件中缺少必要的列，请检查文件格式。")
except Exception as e:
    print(f"发生未知错误: {e}")
