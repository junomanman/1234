import streamlit as st
import google.generativeai as genai

# Page Configuration
st.set_page_config(
    page_title="English Grammar Assistant",
    page_icon="📝",
    layout="wide"
)

# Sidebar for API Key and Settings
with st.sidebar:
    st.header("설정 (Settings)")
    api_key = st.text_input("Gemini API Key 입력", type="password")
    
    # Model Selection
    model_options = ["gemini-3-flash-preview", "gemini-2.0-flash-exp", "gemini-1.5-flash"]
    selected_model = st.selectbox("모델 선택 (Select Model)", model_options, index=0)
    
    st.markdown("[API 키 발급받기](https://aistudio.google.com/app/apikey)")

# Main Content
st.title("📝 영어 문법 학습 도우미 (English Grammar Assistant)")
st.markdown("영문장을 입력하면 문법 오류를 수정하고 설명을 제공합니다.")

# Text Input
user_input = st.text_area("영문장 입력 (Enter English Sentence):", height=150, placeholder="예: I goes to school yesterday.")

# Analysis Logic
if st.button("문법 분석 (Analyze Grammar)"):
    if not api_key:
        st.error("API Key를 입력해주세요.")
    elif not user_input:
        st.warning("분석할 문장을 입력해주세요.")
    else:
        try:
            # Configure Gemini API
            genai.configure(api_key=api_key)
            
            # Use the selected model
            model = genai.GenerativeModel(selected_model)
            
            # Constructing the Prompt
            system_prompt = """
            You are an expert English grammar tutor. 
            Analyze the following text provided by the user.
            1. Identify any grammatical errors.
            2. Explain why they are errors in Korean (so the user can understand).
            3. Provide the corrected version of the text.
            4. Offer a better or more natural alternative if applicable.
            
            Format the output clearly using Markdown.
            """
            
            full_prompt = f"{system_prompt}\n\nUser Text:\n{user_input}"
            
            with st.spinner("분석 중... (Analyzing...)"):
                response = model.generate_content(full_prompt)
                st.success("분석 완료! (Analysis Complete!)")
                st.markdown(response.text)

        except Exception as e:
            st.error(f"오류가 발생했습니다: {e}")
            st.info("API Key가 올바른지, 또는 선택한 모델이 유효한지 확인해주세요.")
