import streamlit as st
import google.generativeai as genai
import os

# 1. 페이지 설정 및 디자인
st.set_page_config(page_title="사내 교육 AI 가이드", layout="centered")
st.title("🤖 사내 교육용 AI 튜터")
st.info("교육 내용에 대해 무엇이든 물어보세요!")

# 2. 보안을 위해 환경변수에서 API 키 로드
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

# 3. 모델 설정 (Gemini 1.5 Flash - 빠르고 효율적)
model = genai.GenerativeModel('gemini-1.5-flash')

# 4. 채팅 기록 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []

# 5. 기존 채팅 내용 표시
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. 사용자 입력 및 답변 생성
if prompt := st.chat_input("질문을 입력하세요..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        # 교육용 페르소나 주입
        full_response = model.generate_content(f"당신은 친절한 사내 교육 담당자입니다. 다음 질문에 답하세요: {prompt}")
        message_placeholder.markdown(full_response.text)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response.text})
