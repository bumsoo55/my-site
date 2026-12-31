
import streamlit as st
import os
from pathlib import Path

# 현재 app.py가 있는 폴더
BASE_DIR = Path(__file__).parent

# 페이지 기본 설정
st.set_page_config(
    page_title="빙수의 디지털 명함",
    page_icon="💳",
    layout="wide"
)

# 왼쪽 사이드바
with st.sidebar:
    st.title("나의 프로필")

    # 프로필 사진이 있으면 표시
    profile_path = BASE_DIR / "profile.jpg"

    if profile_path.exists():
        st.image(str(profile_path), width=200)
    else:
        st.title("😊")

    st.subheader("빙수")
    st.write("MBTI / 성격: INTP")

    st.divider()

    st.subheader("나의 취미")
    st.markdown("""
    - 여행하기
    - 사진 찍기
    - 음악 감상하기
    """)

# 메인 화면
st.title("💳 빙수의 디지털 명함")

# 슬로건
st.header("새로운 경험을 즐기며 나만의 길을 만들어가는 사람")

st.divider()

# 자기소개
st.subheader("안녕하세요! 저는 빙수입니다.")
st.write("저는 새로운 장소를 여행하며 다양한 경험을 하는 것을 좋아합니다.")
st.write("새로운 사람들과 소통하고 다양한 경험을 통해 성장하는 것을 중요하게 생각합니다.")

st.divider()

# 명함 정보: 2열 구성
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("나를 소개합니다")
    st.write("👤 이름: 빙수")
    st.write("✨ 성격: INTP")
    st.write("🎯 관심사: 여행과 새로운 경험")

with col2:
    st.subheader("나의 한마디")
    st.info("다양한 경험을 통해 매일 조금씩 성장하고 싶습니다!")

# 응원 버튼
st.divider()

st.subheader("오늘도 함께 성장해요!")

if st.button("응원 보내기 🎉"):
    st.balloons()
    st.success("만나서 반가워요! 오늘도 좋은 하루 보내세요!")

# ==========================================
# 내가 만든 앱
# ==========================================

st.divider()

st.header("🕹️ 내가 만든 앱")
st.write("직접 만든 다양한 앱과 게임을 만나보세요!")

# 앱 카드 3개를 한 줄에 배치
app1, app2, app3 = st.columns(3)

with app1:
    with st.container(border=True):
        st.subheader("🍽️ 오늘 뭐 먹지?")
        st.write("점심 메뉴를 대신 골라 줍니다.")
        st.page_link(
            "pages/menu.py",
            label="앱 열기",
            icon="🍴"
        )

with app2:
    with st.container(border=True):
        st.subheader("🎮 업다운 게임")
        st.write("7번 안에 숫자를 맞혀 보세요.")
        st.page_link(
            "pages/updown.py",
            label="앱 열기",
            icon="🎯"
        )

with app3:
    with st.container(border=True):
        st.subheader("🚀 내 앱 이름")
        st.write("한 줄 설명")
        st.page_link(
            "pages/my_app.py",
            label="앱 열기",
            icon="✨"
        )

# ==========================================
# 내가 만든 영상
# ==========================================

st.divider()

st.header("🎬 내가 만든 영상")
st.write("AI를 활용하여 직접 제작한 영상을 감상해 보세요!")

# 영상 파일 경로
video_path = BASE_DIR / "my_video.mp4"

if video_path.exists():
    st.video(str(video_path))
    st.caption("AI(Google Flow)로 만든 영상입니다.")
else:
    st.info(
        "📹 영상 파일을 찾을 수 없습니다. "
        "my_video.mp4 파일을 app.py와 같은 폴더에 넣어 주세요."
    )
