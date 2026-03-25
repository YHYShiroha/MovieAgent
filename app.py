import streamlit as st
import time
from agent.react_agent import ReactAgent

# title
st.title("影宝")
st.subheader("您的电影查询与推荐小助手！")
st.divider()

# 初始化Agent实例，并将其存储在Streamlit的会话状态中
if "agent" not in st.session_state:
    st.session_state.agent = ReactAgent()

# 初始化消息列表，用于存储用户和Agent的对话内容
if "message" not in st.session_state:
    st.session_state.message = []

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])

# 用户输入查询
query = st.chat_input()

if query:
    st.chat_message("user").write(query)
    st.session_state["message"].append({"role": "user", "content": query})

    response_messages = []
    with st.spinner("影宝正在思考..."):
        result_stream = st.session_state.agent.execute_stream(query)
        def capture(generator, cache_list):
            """
            处理Agent的流式输出，将每次生成的内容存储在cache_list中，并通过yield返回给调用者。
            Args:
                generator: Agent的流式输出生成器。
                cache_list: 用于存储生成内容的列表。
            Yields:
                str: 每次生成的内容。
            """
            for item in generator:
                cache_list.append(item)
                item += "\n"

                for char in item:
                    time.sleep(0.01)  # 模拟流式输出的延迟
                    yield char

        st.chat_message("assistant").write_stream(capture(result_stream, response_messages))
        st.session_state["message"].append({"role": "assistant", "content": response_messages[-1]})
        st.rerun()