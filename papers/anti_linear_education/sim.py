# 反直觉教育批判：教学范式友好度 唯象模型 伪代码
# 民间反线性教学联合实验室
# 请勿在真实课堂、你家书房、或深夜赶due时运行本代码来代替睡觉
# 支持 --lang {zh,en}，默认 zh；中英文输出数值同源，便于双语论文同步

import argparse

# 双语文案表：键名统一，按 --lang 取用
T = {
    "zh": {
        "scene_linear": "【线性单数纯计算范式】",
        "scene_vector": "【高维向量嵌入范式】",
        "scene_manifold": "【高维流形几何范式】",
        "scene_calculus": "【微积分物理世界原理范式】",
        "verdict_good": "【教学友好】人类认知负荷低，可迁移性强（模型理论上）",
        "verdict_mid": "部分友好，需借助直觉脚手架，仍存认知断层",
        "verdict_bad": "【反人类】认知负荷爆表，可迁移性趋近于零",
        "F": "教学友好度 F = {:.3f}",
        "M": "概念可迁移性 M = {:.3f}",
        "L": "认知负荷 L = {:.3f}",
    },
    "en": {
        "scene_linear": "[Linear single-number pure-computation paradigm]",
        "scene_vector": "[High-dimensional vector-embedding paradigm]",
        "scene_manifold": "[High-dimensional manifold-geometry paradigm]",
        "scene_calculus": "[Calculus-as-physical-world-principle paradigm]",
        "verdict_good": "[Pedagogically friendly] low human cognitive load, strong transfer (theoretically)",
        "verdict_mid": "Partially friendly; needs intuition scaffolding, still has cognitive gaps",
        "verdict_bad": "[Anti-human] cognitive load maxed out, transferability ~ 0",
        "F": "Pedagogical friendliness F = {:.3f}",
        "M": "Concept transferability M = {:.3f}",
        "L": "Cognitive load L = {:.3f}",
    },
}


def calc_friendliness(D_lin, V_dim, I_phys, G_vis, lang="zh"):
    """
    计算某教学范式对碳基人脑的"教学友好度"
    D_lin   : 线性退化度 [0-10]，纯标量计算、无结构映射时取高值（越线性越反人类）
    V_dim   : 表征维度 [0-1000]，越高越能保留概念结构；但需配可视化才有效
    I_phys  : 物理世界直觉锚定度 [0-10]，微积分用真实运动/变化锚定时取高值
    G_vis   : 几何可视化脚手架强度 [0-10]，流形/向量有图形辅助时取高值
    return (F, M, L) : 友好度、可迁移性、认知负荷
    """
    # 生成项：高维表征 + 物理直觉 + 几何可视化 共同抬升友好度
    structure_gain = 0.012 * V_dim          # 高维向量/流形保留结构信息
    anchor_gain = 0.9 * I_phys              # 物理世界原理提供具身锚点
    visual_gain = 0.7 * G_vis               # 几何可视化降低抽象断层

    # 耗散项：线性退化直接拉爆认知负荷
    decay = 1.0 + 0.18 * D_lin

    F = (structure_gain + anchor_gain + visual_gain) / decay

    # 可迁移性：有物理锚 + 几何可视化时高；纯线性最差
    M = (0.5 * I_phys + 0.5 * G_vis) / (1.0 + 0.22 * D_lin + 0.01 * max(0, V_dim - 300))
    # 维度过高而无可视化反而伤迁移：惩罚裸高维
    M = M * (0.6 + 0.04 * G_vis)

    # 认知负荷：线性主导时爆表；高维+可视化缓解
    L = (1.0 + 0.20 * D_lin) / (1.0 + 0.015 * V_dim + 0.08 * G_vis + 0.06 * I_phys)

    return F, M, L


def judge_paradigm(F, lang="zh"):
    """依友好度判定范式是否反人类"""
    t = T[lang]
    if F >= 1.20:
        return t["verdict_good"]
    elif 0.55 < F < 1.20:
        return t["verdict_mid"]
    else:
        return t["verdict_bad"]


# ---------------------- 算例测试 ----------------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="反直觉教育批判 教学友好度模型 / Anti-linear-education friendliness model")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"], help="输出语言 / output language")
    args = ap.parse_args()
    t = T[args.lang]

    # 算例1：传统大学范式——线性单数纯计算，裸标量、零物理锚定、零几何可视化
    F1, M1, L1 = calc_friendliness(D_lin=9.5, V_dim=1, I_phys=0.5, G_vis=0.5, lang=args.lang)
    print(t["scene_linear"], judge_paradigm(F1, args.lang))
    print(t["F"].format(F1), "|", t["M"].format(M1), "|", t["L"].format(L1), "\n")

    # 算例2：高维向量嵌入（如词义/特征向量），但有可视化脚手架
    F2, M2, L2 = calc_friendliness(D_lin=3.0, V_dim=300, I_phys=2.0, G_vis=6.0, lang=args.lang)
    print(t["scene_vector"], judge_paradigm(F2, args.lang))
    print(t["F"].format(F2), "|", t["M"].format(M2), "|", t["L"].format(L2), "\n")

    # 算例3：高维流形几何（如用曲面/相空间理解概念），强可视化
    F3, M3, L3 = calc_friendliness(D_lin=2.0, V_dim=500, I_phys=3.0, G_vis=8.0, lang=args.lang)
    print(t["scene_manifold"], judge_paradigm(F3, args.lang))
    print(t["F"].format(F3), "|", t["M"].format(M3), "|", t["L"].format(L3), "\n")

    # 算例4：微积分用物理世界原理（速度/面积/变化率真实锚定），中高维+可视化
    F4, M4, L4 = calc_friendliness(D_lin=2.5, V_dim=200, I_phys=8.5, G_vis=7.0, lang=args.lang)
    print(t["scene_calculus"], judge_paradigm(F4, args.lang))
    print(t["F"].format(F4), "|", t["M"].format(M4), "|", t["L"].format(L4))
