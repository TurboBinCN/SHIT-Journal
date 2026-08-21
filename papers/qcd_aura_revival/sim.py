# 胶球‑灵气复苏唯象模型 伪代码
# 民间高能玄学联合实验室
# 请勿在真实对撞机、山洞、家中打坐运行本代码
# 支持 --lang {zh,en}，默认 zh；中英文输出数值同源，便于双语论文同步

import argparse

# 双语文案表：键名统一，按 --lang 取用
T = {
    "zh": {
        "scene_mountain": "【深山灵脉洞府】",
        "scene_city": "【超大城市市区】",
        "scene_acc": "【加速器科学城】",
        "scene_cosmic": "【宇宙线暴+火山群喷发】",
        "triggered": "【灵气复苏已触发】可开展炼气活动（模型理论上）",
        "weak": "微弱灵气，个别天赋者或有感应，整体仍为末法",
        "none": "标准末法时代，打坐收效甚微，建议打工",
        "cg": "相对灵气浓度 Cg = {:.3f}",
    },
    "en": {
        "scene_mountain": "[Deep-mountain spirit-vein cave]",
        "scene_city": "[Megacity downtown]",
        "scene_acc": "[Accelerator science city]",
        "scene_cosmic": "[Cosmic-ray storm + volcanic eruption]",
        "triggered": "[Aura revival triggered] cultivation theoretically viable",
        "weak": "Faint aura; a few gifted individuals may sense it, but the world remains in the End-Dharma age",
        "none": "Standard End-Dharma age; meditation barely helps, better keep your day job",
        "cg": "Relative aura concentration Cg = {:.3f}",
    },
}


def calc_aura_concentration(S_geo, S_cos, S_acc, D_emi, tau):
    """
    计算地表稳态胶球(灵气)相对浓度
    S_geo: 地质灵脉源项 [0‑10]，板块断裂带取值高，平原取值低
    S_cos: 宇宙线轰击源项 [0‑5]，太阳活动极大期升高
    S_acc: 人类加速器集群溢出源项 [0‑3]，加速器越多数值越大
    D_emi: 电磁耗散系数 [0‑100]，城市高，深山岩洞趋近于0
    tau: 假想低能胶球团簇寿命，受地下拓扑禁闭约束
    return Cg: 稳态灵气相对浓度
    """
    # 总生成速率
    generate_rate = S_geo + S_cos + S_acc

    # 耗散速率：电磁噪声主导地表胶球解体
    decay_rate = (1.0 / tau) + 0.04 * D_emi

    # 稳态浓度：生成 / 耗散
    Cg = generate_rate / decay_rate

    return Cg


def judge_apocalypse_aura(Cg, C_th = 0.85, lang = "zh"):
    """判断是否触发灵气复苏事件"""
    t = T[lang]
    if Cg >= C_th:
        return t["triggered"]
    elif 0.2 < Cg < C_th:
        return t["weak"]
    else:
        return t["none"]


# ---------------------- 算例测试 ----------------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="胶球-灵气复苏唯象模型 / Aura-revival phenomenological model")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"], help="输出语言 / output language")
    args = ap.parse_args()
    t = T[args.lang]
    C_th = 0.85

    # 算例1：西部深山断裂带，洞天福地，电磁干扰极低
    cg1 = calc_aura_concentration(S_geo=8.2, S_cos=1.1, S_acc=0.1, D_emi=2.0, tau=1200)
    print(t["scene_mountain"], judge_apocalypse_aura(cg1, C_th, args.lang))
    print(t["cg"].format(cg1), "\n")

    # 算例2：一线城市市中心，基站密集
    cg2 = calc_aura_concentration(S_geo=1.0, S_cos=1.1, S_acc=0.3, D_emi=88.0, tau=1200)
    print(t["scene_city"], judge_apocalypse_aura(cg2, C_th, args.lang))
    print(t["cg"].format(cg2), "\n")

    # 算例3：大型加速器集群周边（无屏蔽，高能胶球瞬间衰变，本模型只算假想低能溢出）
    cg3 = calc_aura_concentration(S_geo=2.5, S_cos=1.1, S_acc=2.8, D_emi=35.0, tau=1200)
    print(t["scene_acc"], judge_apocalypse_aura(cg3, C_th, args.lang))
    print(t["cg"].format(cg3), "\n")

    # 算例4：宇宙线暴 + 全球多处火山同时活动，复苏场景
    cg4 = calc_aura_concentration(S_geo=9.0, S_cos=4.8, S_acc=2.2, D_emi=40.0, tau=1200)
    print(t["scene_cosmic"], judge_apocalypse_aura(cg4, C_th, args.lang))
    print(t["cg"].format(cg4))