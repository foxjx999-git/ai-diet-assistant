import streamlit as st
import json
from ai_client import ask_ai
from memory import load_messages, save_messages

st.title("减脂AI助手")

messages = load_messages()

if st.button("清空聊天记录"):
    messages = [
        {
            "role": "system",
            "content": messages[0]["content"]
        }
    ]
    save_messages(messages)
    st.rerun()


def show_ai_message(content, key_suffix):
    try:
        start = content.find("{")
        end = content.rfind("}") + 1

        if start == -1 or end == 0:
            st.write(content)
            return

        json_str = content[start:end]
        result = json.loads(json_str)

        if result["type"] == "reason_analysis":
            st.subheader("原因分析")

            st.write("主要原因：", result["main_reason"])
            st.write("次要原因：", result["secondary_reason"])

            st.write("建议：")
            for item in result["suggestions"]:
                st.write("-", item)

            report_text = f"""减脂原因分析报告

主要原因：
{result["main_reason"]}

次要原因：
{result["secondary_reason"]}

建议：
"""
            for item in result["suggestions"]:
                report_text += f"- {item}\n"

            st.download_button(
                label="下载分析报告",
                data=report_text,
                file_name="reason_analysis_report.txt",
                mime="text/plain",
                key=f"reason_download_{key_suffix}"
            )

        elif result["type"] == "meal_plan":
            st.subheader("三餐饮食安排")

            st.write("早餐：")
            for item in result["breakfast"]:
                st.write("-", item)

            st.write("午餐：")
            for item in result["lunch"]:
                st.write("-", item)

            st.write("晚餐：")
            for item in result["dinner"]:
                st.write("-", item)

            st.write("建议原因：")
            for item in result["reasons"]:
                st.write("-", item)

            st.write("关键追问：", result["follow_up"])

            report_text = "三餐饮食安排报告\n\n"

            report_text += "早餐：\n"
            for item in result["breakfast"]:
                report_text += f"- {item}\n"

            report_text += "\n午餐：\n"
            for item in result["lunch"]:
                report_text += f"- {item}\n"

            report_text += "\n晚餐：\n"
            for item in result["dinner"]:
                report_text += f"- {item}\n"

            report_text += "\n建议原因：\n"
            for item in result["reasons"]:
                report_text += f"- {item}\n"

            report_text += f"\n关键追问：\n{result['follow_up']}\n"

            st.download_button(
                label="下载饮食安排报告",
                data=report_text,
                file_name="meal_plan_report.txt",
                mime="text/plain",
                key=f"meal_download_{key_suffix}"
            )

        else:
            st.write(content)

    except Exception as e:
        st.write(content)


# 显示历史对话
for index, msg in enumerate(messages):
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])

    elif msg["role"] == "assistant":
        with st.chat_message("assistant"):
            show_ai_message(msg["content"], key_suffix=f"history_{index}")


# 聊天输入框
user_input = st.chat_input("请输入你的问题：")

if user_input:
    messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    answer = ask_ai(messages)

    messages.append({"role": "assistant", "content": answer})
    save_messages(messages)

    with st.chat_message("assistant"):
        show_ai_message(answer, key_suffix=f"new_{len(messages)}")