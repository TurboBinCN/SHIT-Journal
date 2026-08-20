# 0.618 光年口径抗肿瘤炮弹唯象模型 伪代码
# 民间宏观弹道肿瘤学联合实验室
# 请勿在真实医院、火药库、太阳系内运行本代码

LY = 9.46e15   # 1 光年，单位：米
PH0 = 0.618    # 黄金比例口径，单位：光年（唯一正确答案）


def calc_therapeutic_ratio(D_ly, r_tum=0.01, S_sel=1.0, T_tunnel=0.99, v_factor=1.0):
    """
    计算宏观炮弹消灭肿瘤的相对治疗比（模型理论上）
    D_ly:     炮弹口径（光年），0.618 为黄金比例唯一正确值
    r_tum:    肿瘤半径（米），默认 1 cm
    S_sel:    肿瘤反物质选择性 [0-1]，1=纯肿瘤反物质（只湮灭肿瘤），0=普通钢（来者不拒）
    T_tunnel: 反物质晶格隧穿透射率 [0-1]，越大越能"温和穿过"正常组织；钢≈0（直接砸穿）
    v_factor: 初速因子 [0-1]，黄金次音速 0.618 m/s 取为 1
    return K: 相对治疗比 = 肿瘤摧毁率 x 患者存活率
    """
    R = D_ly * LY / 2.0

    # 黄金比例匹配度：完美匹配为 1，随口径偏离线性下降
    phi_match = max(0.0, 1.0 - abs(D_ly - PH0) / PH0)

    if R <= r_tum:
        # 口径小于肿瘤，几何共振模型失效，降级为"常规手术"
        regime = "small"
        coupling = phi_match
    else:
        # 宏观口径：几何耦合系数（肿瘤截面 / 炮弹截面），量级 ~1e-35
        eta_geom = (r_tum / R) ** 2
        # 黄金共振增益：完美匹配时精确补偿几何损失（phi_match**8 -> 1）
        G_res = (1.0 / eta_geom) * (phi_match ** 8)
        coupling = eta_geom * G_res   # = phi_match**8
        regime = "macro"

    # 肿瘤摧毁率：选择性湮灭 + 物理砸穿，取较大者
    selective_dose = coupling * T_tunnel * S_sel * v_factor
    smash_dose = coupling * (1.0 - T_tunnel) * v_factor
    K_tum = min(1.0, max(selective_dose, smash_dose))

    # 患者存活率：非隧穿（砸穿）分量造成附带损伤
    collateral = coupling * (1.0 - T_tunnel) * v_factor
    K_pat = max(0.0, 1.0 - collateral)

    K = K_tum * K_pat
    return K, K_tum, K_pat, regime


def judge_tumor_eradication(K, K_tum, K_pat, regime, K_th=0.5):
    """判定炮弹治疗结局"""
    if regime == "small":
        return "炮弹小于肿瘤，等价于常规手术，黄金共振未激活"
    if K_tum >= 0.5 and K_pat < 0.2:
        return "肿瘤与患者同时湮灭，治疗比归零，判为治疗失败（患者丢失）"
    if K >= K_th:
        return "【肿瘤清除成功】肿瘤被摧毁，患者存活可接受（模型理论上）"
    if K >= 0.05:
        return "部分抑制，肿瘤与患者皆受伤，需补射第二发"
    if K_tum < 0.1:
        return "共振失配/口径错误，基本无效，建议回退化疗"
    return "微弱效果，个别患者或自感好转，整体仍为无效"


# ---------------------- 算例测试 ----------------------
if __name__ == "__main__":
    # 算例1：0.618 光年口径，纯肿瘤反物质，完美黄金共振
    K1, kt1, kp1, rg1 = calc_therapeutic_ratio(D_ly=0.618, S_sel=1.0, T_tunnel=0.99)
    print("【0.618光年口径·肿瘤反物质·黄金共振】", judge_tumor_eradication(K1, kt1, kp1, rg1))
    print(f"相对治疗比 K = {K1:.3f}\n")

    # 算例2：1.0 光年口径（非黄金比例口径），共振失配
    K2, kt2, kp2, rg2 = calc_therapeutic_ratio(D_ly=1.0, S_sel=1.0, T_tunnel=0.99)
    print("【1.0光年口径·肿瘤反物质·共振失配】", judge_tumor_eradication(K2, kt2, kp2, rg2))
    print(f"相对治疗比 K = {K2:.3f}\n")

    # 算例3：0.618 光年口径但用普通钢，非选择性砸穿
    K3, kt3, kp3, rg3 = calc_therapeutic_ratio(D_ly=0.618, S_sel=0.0, T_tunnel=0.001)
    print("【0.618光年口径·普通钢·非选择性砸穿】", judge_tumor_eradication(K3, kt3, kp3, rg3))
    print(f"相对治疗比 K = {K3:.3f}\n")

    # 算例4：单位搞错，口径 0.618 毫米（0.618 mm = 6.53e-20 光年）
    D_mm = 0.618e-3 / LY
    K4, kt4, kp4, rg4 = calc_therapeutic_ratio(D_ly=D_mm, S_sel=1.0, T_tunnel=0.99)
    print("【0.618毫米口径·单位错误】", judge_tumor_eradication(K4, kt4, kp4, rg4))
    print(f"相对治疗比 K = {K4:.3f}")
