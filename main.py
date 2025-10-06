import numpy as np

#累计收益
def cumulative_return(principal, result_value):
    return (result_value - principal) / result_value

#最大回撤
def maximum_draw_down(P, X, principal):
    values = []
    current_value = principal
    for i in range(len(P)):
        current_value += X[i] * (P[i + 1] - P[i])
        values.append(current_value)

    max_value = principal
    draw_downs = []
    for value in values:
        if value > max_value:
            max_value = value
        draw_down = (max_value - value) / max_value
        draw_downs.append(draw_down)

    return max(draw_downs)

#夏普比率
def sharpe_ratio(V):
    #每日收益率
    daily_returns = []
    for i in range(1, len(V)):
        daily_return = (V[i] - V[i - 1])/ V[i - 1]
        daily_returns.append(daily_return)

    average_return = np.mean(daily_returns)
    std_return = np.std(daily_returns)

    risk_free_rate = 0

    if std_return == 0:
        return 0

    sharpe = (average_return - risk_free_rate) / std_return
    return sharpe