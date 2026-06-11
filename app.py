import streamlit as st


st.set_page_config(
    page_title="Streamlit 배포 테스트",
    page_icon="✅",
    layout="centered",
)

st.title("✅ Streamlit 배포 테스트")
st.write("아주 간단한 웹앱입니다. 배포가 정상적으로 되는지 확인하기 위한 샘플입니다.")

name = st.text_input("이름을 입력하세요", placeholder="예: YUHO")

if name:
    st.success(f"{name}님, Streamlit 앱이 정상 작동 중입니다!")
else:
    st.info("이름을 입력하면 메시지가 표시됩니다.")

st.divider()

st.subheader("간단 카운터")
count = st.slider("숫자를 선택하세요", min_value=0, max_value=100, value=10)
st.write(f"선택한 숫자: **{count}**")

st.caption("Made with Streamlit")
