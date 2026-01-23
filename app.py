import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="현대 작곡가 작품 연주 비중 분석",
    layout="wide"
)

st.title("🎼 현대 작곡가 작품, 한 연주회에서 얼마나 연주될까?")
st.caption("국제 통계 및 한국 공연계 경향 요약")

st.markdown("""
### 🔍 연구 개요
본 페이지는 최근 클래식 공연 프로그램을 기준으로
현대 작곡가 작품의 연주 비중을 요약한 자료입니다.
""")

data = {
    "구분": ["전 세계 평균", "미국", "영국", "한국 (추정)"],
    "현대 작곡가 작품 비중 (%)": [14, 20, 15, 5]
}

df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

fig, ax = plt.subplots()
ax.bar(df["구분"], df["현대 작곡가 작품 비중 (%)"])
ax.set_ylabel("비중 (%)")
ax.set_xlabel("지역")
ax.set_ylim(0, 25)

st.pyplot(fig)

st.markdown("""
### 🇰🇷 한국 공연계 해석
- 정기연주회는 전통 레퍼토리 중심
- 현대 작곡가 작품은 특정 기획 공연에서 주로 연주됨
""")
