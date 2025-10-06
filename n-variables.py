import pulp
import pandas as pd


def maximize_pd_xd(N, p):
    """
    最大化 Σp(d)x_d，满足以下约束：
    - x_0 = 0
    - 0 <= x_d <= 100 对于所有d=1,2,...,N
    - |x_d - x_{d-1}| <= 10 对于所有d=1,2,...,N

    参数:
        N: 变量的数量
        p: 长度为N的列表，包含p(d)的值

    返回:
        优化结果和变量的最优值
    """
    # 创建最大化问题
    prob = pulp.LpProblem("Maximize_pd_xd", pulp.LpMaximize)

    # 创建变量
    x = [pulp.LpVariable(f"x_{d}", lowBound=0, upBound=100) for d in range(N + 1)]

    # 设置x_0 = 0
    prob += x[0] == 0, "Initial_condition"

    # 添加差分约束 |x_d - x_{d-1}| <= 10
    for d in range(1, N + 1):
        prob += x[d] - x[d - 1] <= 10, f"Diff_upper_{d}"
        prob += x[d] - x[d - 1] >= -10, f"Diff_lower_{d}"

    # 设置目标函数 Σp(d)x_d (注意p的索引从1开始)
    prob += pulp.lpSum(p[d - 1] * x[d] for d in range(1, N + 1)), "Objective"

    # 解决问题
    prob.solve()

    # 收集结果
    status = pulp.LpStatus[prob.status]
    objective_value = pulp.value(prob.objective)
    x_values = [pulp.value(var) for var in x]

    return {
        "status": status,
        "objective_value": objective_value,
        "x_values": x_values
    }


# 从 CSV 文件读取数据
def read_p_from_csv(file_path, column_name):
    df = pd.read_csv(file_path)
    p = df[column_name].tolist()
    return p


# 示例使用
if __name__ == "__main__":
    # N = 5
    # p = [1, -2, 3, -4, 5]

    file_path = r"C:\Users\吴竞航\Desktop\江泽涵杯\B题数据\hs300.csv"
    # 替换为包含 p 值的列名
    column_name = "收盘价"
    p = read_p_from_csv(file_path, column_name)
    P = [p[i + 1] - p[i] for i in range(len(p) - 1)]

    print("len(p): ", len(p))
    print("p: ", p)

    # 解决问题
    result = maximize_pd_xd(len(P), P)

    # 打印结果
    print("优化状态:", result["status"])
    print("目标函数最大值:", result["objective_value"])
    # print("变量最优值:")
    # for d, val in enumerate(result["x_values"]):
    #     print(f"x_{d} = {val}")