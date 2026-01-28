import streamlit as st

# --- 页面设置 ---
st.set_page_config(page_title="Ch5-6-4: 活度系数模型", layout="centered")

# --- 侧边栏：老师模式 ---
st.sidebar.title("🔧 调试设置")
unlock_all = st.sidebar.checkbox("我是老师 (一键解锁所有关卡)", value=False)

# --- 初始化状态 ---
if 'level_mod' not in st.session_state:
    st.session_state.level_mod = 1 
if 'q_status_mod' not in st.session_state:
    st.session_state.q_status_mod = {} 

# --- 核心函数 ---
def create_question(q_id, q_text, options, correct_idx, recall_title, recall_content):
    st.markdown(f"#### Q{q_id}: {q_text}")
    key = f"q_{q_id}_mod"
    user_choice = st.radio("请选择：", options, key=key, index=None)
    submit = st.button(f"提交 Q{q_id}", key=f"btn_{q_id}_mod")
    
    is_correct = False
    if submit and user_choice:
        if options.index(user_choice) == correct_idx:
            st.success("✅ 正确！")
            st.session_state.q_status_mod[q_id] = True
            is_correct = True
        else:
            st.error("❌ 错误")
            st.session_state.q_status_mod[q_id] = False
            with st.expander(f"💡 {recall_title} (点我补课)", expanded=True):
                st.info(recall_content)
    elif st.session_state.q_status_mod.get(q_id, False):
        st.success("✅ 已通过")
        is_correct = True
    st.markdown("---")
    return is_correct

# --- 标题区 ---
st.title("📈 第五章 第6节(4)：活度系数模型")
st.write("我们需要数学方程来描述 $G^E$。从最简单的“抛物线”到复杂的“局部组成”，模型在进化。")
st.info("🎯 **任务**：理解 Margules, Wilson, NRTL 等模型的特点及适用范围。")

# ==========================================
# 关卡 1：简单模型 (Empirical Models) - 4题
# ==========================================
st.header("第一关：经验模型 (Margules & Van Laar) 📐")
st.caption("这一关有4道题，掌握最早期的简单模型。")

# Q1: 单参数 Margules 方程
q1_ok = create_question(
    q_id=1,
    q_text="对于二元体系，单参数 Margules 方程假设 $G^E/RT = A x_1 x_2$。这意味着 $\\ln \\gamma_1$ 与 $x_2$ 的关系是？",
    options=[
        "ln γ1 = A * x2",
        "ln γ1 = A * x2^2 (平方关系)",
        "ln γ1 = A / x2",
        "ln γ1 = A"
    ],
    correct_idx=1,
    recall_title="对称抛物线",
    recall_content="**数学推导**\n\n"
                   "根据 $\\ln \\gamma_1 = [\\frac{\\partial (n G^E/RT)}{\\partial n_1}]$ 推导：\n"
                   "若 $G^E/RT = A x_1 x_2$，则 $\\ln \\gamma_1 = A x_2^2$。\n"
                   "这是一个对称的方程，意味着 $\\ln \\gamma_1^\\infty = \\ln \\gamma_2^\\infty = A$。"
)

# Q2: 无限稀释活度系数
q2_ok = create_question(
    q_id=2,
    q_text="在双参数 Margules 方程中，参数 $A_{12}$ 和 $A_{21}$ 的物理意义通常对应于：",
    options=[
        "纯组分的蒸汽压",
        "无限稀释活度系数的对数 (ln γ1_inf, ln γ2_inf)",
        "临界温度",
        "分子量比"
    ],
    correct_idx=1,
    recall_title="端点值",
    recall_content="**从端点定参数**\n\n"
                   "当 $x_1 \\to 0$ ($x_2 \\to 1$) 时，$\\ln \\gamma_1 = A_{12}$。\n"
                   "这意味着模型参数可以直接通过测量无限稀释时的活度系数来确定。\n"
                   "这是拟合模型参数最常用的方法之一。"
)

# Q3: 适用性
q3_ok = create_question(
    q_id=3,
    q_text="Margules 和 Van Laar 方程主要适用于什么类型的混合物？",
    options=[
        "强极性、形成氢键的复杂混合物",
        "结构简单、化学性质相似或中等偏差的混合物",
        "高分子聚合物溶液",
        "电解质溶液"
    ],
    correct_idx=1,
    recall_title="简单粗暴",
    recall_content="**早期模型的局限**\n\n"
                   "这两个模型没有深厚的微观理论基础，主要是数学拟合。\n"
                   "它们适合处理分子大小相近、相互作用不太复杂的体系（如苯-环己烷）。\n"
                   "遇到强极性体系（如醇-水），它们往往拟合得不够好。"
)

# Q4: Van Laar 的特点
q4_ok = create_question(
    q_id=4,
    q_text="相比于 Margules，Van Laar 方程引入了由分子体积比导致的____性。",
    options=[
        "不对称 (Asymmetry)",
        "温度无关",
        "压力无关",
        "线性"
    ],
    correct_idx=0,
    recall_title="稍微灵活一点",
    recall_content="**不对称性**\n\n"
                   "如果两个分子大小差异很大，$\ln \gamma_1$ 和 $\ln \gamma_2$ 的曲线形状会不对称。\n"
                   "Van Laar 方程能比单参数 Margules 更好地描述这种不对称性。"
    )

# --- 判定 1 ---
if (q1_ok and q2_ok and q3_ok and q4_ok) or unlock_all:
    if st.session_state.level_mod < 2:
        st.session_state.level_mod = 2
    st.success("🎉 第一关通关！你已经能够驾驭这些经典的经验方程了。")
else:
    st.warning("🔒 下一关已锁定。")

# ==========================================
# 关卡 2：局部组成模型 (Local Composition)
# ==========================================
if st.session_state.level_mod >= 2 or unlock_all:
    st.header("第二关：微观革命 (Wilson, NRTL) 🧬")
    st.caption("分子也是有偏好的，它们更喜欢和自己“玩得来”的分子待在一起。")

    # Q5: 局部组成的概念
    q5_ok = create_question(
        q_id=5,
        q_text="Wilson 方程引入了“局部组成”概念，认为分子 i 周围出现分子 j 的概率：",
        options=[
            "等于本体溶液中 j 的摩尔分数 (随机混合)",
            "不等于本体浓度，而是与 i-j 相互作用能量有关 (非随机)",
            "总是 0",
            "总是 1"
        ],
        correct_idx=1,
        recall_title="物以类聚",
        recall_content="**Non-Randomness**\n\n"
                   "如果 i 和 j 互相吸引，那么 i 身边就会聚集更多的 j。\n"
                   "局部浓度 $x_{ji}$ 与本体浓度 $x_j$ 不同。\n"
                   "引入这个概念，使得 Wilson/NRTL 方程能极好地描述强极性体系（如乙醇-水）。"
    )

    # Q6: Wilson 的软肋
    q6_ok = create_question(
        q_id=6,
        q_text="虽然 Wilson 方程在 VLE 计算中非常精确，但它有一个致命的数学缺陷，导致它**不能**用于计算：",
        options=[
            "气液平衡 (VLE)",
            "液液平衡 (LLE, 液相分层)",
            "共沸点",
            "泡点压力"
        ],
        correct_idx=1,
        recall_title="无法分层",
        recall_content="**Wilson 无法描述 LLE**\n\n"
                   "Wilson 方程的数学形式决定了它总是预测 $G^E$ 的二阶导数为正，无法描述出现两个极小值的情况。\n"
                   "所以遇到油水分离这种液液分层问题，必须用 NRTL 或 UNIQUAC，千万别用 Wilson！"
    )

    if (q5_ok and q6_ok) or unlock_all:
        if st.session_state.level_mod < 3:
            st.session_state.level_mod = 3
        st.success("🎉 第二关通关！记住：VLE 用 Wilson 很好，但 LLE 要避开它。")
    else:
        st.warning("🔒 最终关已锁定。")

# ==========================================
# 关卡 3：预测模型 (Group Contribution)
# ==========================================
if st.session_state.level_mod >= 3 or unlock_all:
    st.header("第三关：乐高积木 (UNIFAC) 🧱")
    st.caption("如果没有实验数据怎么办？我们可以“拼”出来。")

    # Q7: UNIFAC 的核心思想
    q7_ok = create_question(
        q_id=7,
        q_text="UNIFAC 模型认为，溶液不是分子的混合物，而是____的混合物。",
        options=[
            "原子",
            "官能团 (Functional Groups)",
            "离子",
            "夸克"
        ],
        correct_idx=1,
        recall_title="Solution of Groups",
        recall_content="**拆分与重组**\n\n"
                   "例如：乙醇 (CH3-CH2-OH) + 正丙醇 (CH3-CH2-CH2-OH)。\n"
                   "在 UNIFAC 看来，这就是一堆 CH3, CH2, OH 基团在混合。\n"
                   "只要知道这些基团之间的相互作用参数，就能预测任何分子的活度系数。"
    )

    # Q8: UNIQUAC/UNIFAC 的两部分
    q8_ok = create_question(
        q_id=8,
        q_text="UNIQUAC 和 UNIFAC 方程都将 $\\ln \\gamma$ 分为两部分：Combinatorial (组合项) 和 Residual (剩余项)。其中组合项主要考虑的是：",
        options=[
            "分子间能量相互作用",
            "温度的影响",
            "分子的尺寸和形状差异 (熵效应)",
            "压力的影响"
        ],
        correct_idx=2,
        recall_title="大小 vs 能量",
        recall_content="**熵 + 焓**\n\n"
                   "- **Combinatorial (组合项)**：由分子大小、形状不同引起的熵变（大胖子和小瘦子混合）。\n"
                   "- **Residual (剩余项)**：由基团间能量作用引起的焓变（喜欢还是讨厌）。"
    )

    if (q7_ok and q8_ok) or unlock_all:
        st.success("🏆 全通关！\n\n"
                   "模型选择指南：\n"
                   "1. **简单体系**：Margules, Van Laar。\n"
                   "2. **强非理想 (VLE)**：Wilson (首选)。\n"
                   "3. **液液分层 (LLE)**：NRTL, UNIQUAC。\n"
                   "4. **没数据**：UNIFAC。")
