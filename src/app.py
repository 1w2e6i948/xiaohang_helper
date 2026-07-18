import sys
from pathlib import Path

# 修复模块导入路径
sys.path.insert(0, str(Path(__file__).parent.parent.resolve()))

import streamlit as st
import time
from src.prompts import load_school_info, get_system_prompt
from src.api import call_ai_api

# ========== 初始化状态 ==========
if "history" not in st.session_state:
    st.session_state["history"] = []
if "question" not in st.session_state:
    st.session_state["question"] = ""

# ========== 页面主界面 ==========
st.title("小航 · 郑州航院校园信息助手")
role = st.selectbox("你是?", ["新生", "在校生", "教师"])

# ========== 推荐问题分类标签页 ==========
st.markdown("**试试这些问题：**")
tab1, tab2, tab3 = st.tabs(["新生指南", "办事流程", "应急防骗"])

with tab1:
    new_questions = ["报到那天先去哪?", "学费什么时候交?", "宿舍是4人间还是6人间?", "军训要准备什么?"]
    cols = st.columns(2)
    for i, q in enumerate(new_questions):
        with cols[i % 2]:
            if st.button(q, key=f"new_{i}"):
                st.session_state["question"] = q
                st.rerun()

with tab2:
    handle_questions = ["怎么开在读证明?", "校园卡丢了怎么补?", "转专业怎么转?", "宿舍调整怎么申请?"]
    cols = st.columns(2)
    for i, q in enumerate(handle_questions):
        with cols[i % 2]:
            if st.button(q, key=f"handle_{i}"):
                st.session_state["question"] = q
                st.rerun()

with tab3:
    safe_questions = ["有人冒充辅导员要钱怎么办?", "校园诈骗怎么举报?", "心理问题找谁?", "校园110电话是多少?"]
    cols = st.columns(2)
    for i, q in enumerate(safe_questions):
        with cols[i % 2]:
            if st.button(q, key=f"safe_{i}"):
                st.session_state["question"] = q
                st.rerun()

# 问题输入框
question = st.text_input("有啥想问的?", key="question")

# ========== AI 问答核心逻辑 ==========
if question and question.strip():
    # 数据文件缺失检测
    data_dir = Path(__file__).parent.parent / "data"
    files = list(data_dir.glob("*.md"))
    if not files:
        st.warning("数据文件缺失，请补齐 data/ 目录下的 md 文件")
    else:
        # 组装消息
        system_prompt = get_system_prompt(role, load_school_info())
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ]

        # 调用API + 加载提示
        start_time = time.time()
        with st.spinner("小航正在思考..."):
            success, content = call_ai_api(messages)
        end_time = time.time()

        if success:
            # 显示回答 + 元信息
            st.markdown(content)
            st.caption(f"回答字数：{len(content)} 字 · 耗时：{end_time - start_time:.1f} 秒")

            # 追加问答历史
            st.session_state["history"].append({
                "time": time.strftime("%H:%M:%S"),
                "role": role,
                "question": question,
                "answer": content
            })
        else:
            st.error(content)

# 空输入提示
elif question != "":
    st.info("请输入你的问题")

# ========== 电话黄页静态兜底 ==========
st.divider()
st.header("📞 电话黄页(静态兜底)")
st.caption("AI 答不上来时，可以直接查这里")
yellow_page = """| 部门 | 电话 |
|------|------|
| 校园110(保卫处24h) | 0371-61916110 ⚠ 以官方为准 |
| 学校总值班室 | 0371-61911000 ⚠ 以官方为准 |
| 后勤管理处 | 0371-61912800 ⚠ 以官方为准 |
| 后勤服务热线/物业报修 | 0371-61913110 ⚠ 以官方为准 |
| 校医院急诊(24h) | 0371-61912730 ⚠ 以官方为准 |
| 招生办公室 | 0371-61916161 ⚠ 以官方为准 |
| 信息管理中心(网信中心) | 0371-61912718 ⚠ 以官方为准 |
"""
st.markdown(yellow_page)

# ========== 问答历史区 + 清空按钮 ==========
st.divider()
col_history, col_clear = st.columns([4, 1])
with col_history:
    st.header("问答历史")
with col_clear:
    if st.button("清空历史"):
        st.session_state["history"] = []
        st.rerun()

for item in reversed(st.session_state["history"]):
    st.markdown(f"**[{item['time']}] {item['role']} 提问：**{item['question']}")
    st.markdown(f"回答：{item['answer']}")
    st.caption("---")