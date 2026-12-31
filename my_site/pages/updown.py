
import streamlit as st
import random

# ==========================================
# 1. 페이지 설정
# ==========================================

st.set_page_config(
    page_title="업다운 어드벤처",
    page_icon="🎯",
    layout="centered"
)

LEVELS = {
    "쉬움": {"max": 50, "chance": 8, "bonus": 0},
    "보통": {"max": 100, "chance": 7, "bonus": 5},
    "어려움": {"max": 500, "chance": 9, "bonus": 10}
}

# ==========================================
# 2. 세션 상태 초기화
# ==========================================

defaults = {
    "level": "보통",
    "coins": 0,
    "best_record": {"쉬움": None, "보통": None, "어려움": None},
    "total_wins": 0,
    "streak": 0,
    "max_streak": 0,
    "answer": None,
    "count": 0,
    "bonus_chances": 0,
    "history": [],
    "game_over": False,
    "result": "",
    "range_hint": "",
    "parity_hint": "",
    "chest_reward": 0,
    "last_reward": 0,
    "title": "숫자 초보"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# 3. 게임 초기화
# ==========================================

def reset_game():
    level = st.session_state.level

    st.session_state.answer = random.randint(
        1, LEVELS[level]["max"]
    )
    st.session_state.count = 0
    st.session_state.bonus_chances = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.result = ""
    st.session_state.range_hint = ""
    st.session_state.parity_hint = ""
    st.session_state.chest_reward = 0
    st.session_state.last_reward = 0


if st.session_state.answer is None:
    reset_game()


# ==========================================
# 4. 칭호 시스템
# ==========================================

def update_title():
    wins = st.session_state.total_wins
    streak = st.session_state.max_streak

    if wins >= 30:
        st.session_state.title = "👑 숫자의 전설"
    elif wins >= 15:
        st.session_state.title = "💎 숫자 마스터"
    elif wins >= 5:
        st.session_state.title = "🏅 숫자 탐험가"
    elif streak >= 3:
        st.session_state.title = "🔥 연승 도전자"
    else:
        st.session_state.title = "🌱 숫자 초보"


# ==========================================
# 5. 게임 성공 처리
# ==========================================

def win_game():
    level = st.session_state.level
    count = st.session_state.count

    # 최고 기록 갱신
    best = st.session_state.best_record[level]

    new_record = best is None or count < best

    if new_record:
        st.session_state.best_record[level] = count

    # 코인 보상
    reward = max(5, 30 - (count - 1) * 3)
    reward += LEVELS[level]["bonus"]

    st.session_state.coins += reward
    st.session_state.last_reward = reward

    # 보물상자 보상
    chest = random.randint(5, 20)
    st.session_state.chest_reward = chest
    st.session_state.coins += chest

    # 승리 및 연승 기록
    st.session_state.total_wins += 1
    st.session_state.streak += 1

    st.session_state.max_streak = max(
        st.session_state.max_streak,
        st.session_state.streak
    )

    update_title()

    st.session_state.game_over = True

    if new_record:
        st.session_state.result = "🏆 새로운 최고 기록 달성!"
    else:
        st.session_state.result = "🎉 정답입니다!"

    st.session_state.result += (
        f"\n\n🪙 게임 보상: {reward}코인"
        f"\n🎁 보물상자 보상: {chest}코인"
    )


# ==========================================
# 6. 상점 아이템 구매
# ==========================================

def buy_item(item):
    prices = {
        "extra": 20,
        "range": 15,
        "parity": 10
    }

    price = prices[item]

    if st.session_state.game_over:
        st.warning("게임 중에만 아이템을 사용할 수 있습니다.")

    elif st.session_state.coins < price:
        st.warning("코인이 부족합니다!")

    elif item == "extra" and st.session_state.bonus_chances > 0:
        st.warning("추가 기회는 한 번만 사용할 수 있습니다.")

    elif item == "range" and st.session_state.range_hint:
        st.warning("이미 범위 힌트를 사용했습니다.")

    elif item == "parity" and st.session_state.parity_hint:
        st.warning("이미 홀짝 힌트를 사용했습니다.")

    else:
        st.session_state.coins -= price

        if item == "extra":
            st.session_state.bonus_chances += 1
            st.success("❤️ 추가 기회 1회를 획득했습니다!")

        elif item == "range":
            answer = st.session_state.answer
            start = ((answer - 1) // 10) * 10 + 1
            end = min(start + 9, LEVELS[
                st.session_state.level
            ]["max"])

            st.session_state.range_hint = (
                f"정답은 {start}~{end} 사이에 있습니다."
            )

        elif item == "parity":
            answer = st.session_state.answer

            if answer % 2 == 0:
                st.session_state.parity_hint = "정답은 짝수입니다!"
            else:
                st.session_state.parity_hint = "정답은 홀수입니다!"


# ==========================================
# 7. 게임 화면
# ==========================================

st.title("🎯 업다운 어드벤처")
st.caption("숫자를 찾고, 보물을 모으고, 숫자 마스터에 도전하세요!")

st.divider()

# 난이도 선택
st.subheader("🎮 난이도 선택")

selected_level = st.selectbox(
    "게임 난이도",
    ["쉬움", "보통", "어려움"],
    index=["쉬움", "보통", "어려움"].index(
        st.session_state.level
    )
)

if selected_level != st.session_state.level:
    st.session_state.level = selected_level
    reset_game()
    st.rerun()

max_number = LEVELS[st.session_state.level]["max"]
max_chance = (
    LEVELS[st.session_state.level]["chance"]
    + st.session_state.bonus_chances
)

# ==========================================
# 8. 내 정보
# ==========================================

st.divider()
st.subheader("👤 나의 게임 정보")

col1, col2 = st.columns(2)

with col1:
    st.metric("🪙 보유 코인", st.session_state.coins)
    st.metric("🏆 총 승리", st.session_state.total_wins)

with col2:
    st.metric("🔥 현재 연승", st.session_state.streak)
    st.metric("🎖️ 나의 칭호", st.session_state.title)

# 최고 기록
st.subheader("🏅 난이도별 최고 기록")

for level in ["쉬움", "보통", "어려움"]:
    record = st.session_state.best_record[level]

    if record is None:
        st.write(f"**{level}:** 아직 기록이 없습니다.")
    else:
        st.write(f"**{level}:** {record}번 만에 성공!")

# ==========================================
# 9. 아이템 상점
# ==========================================

st.divider()
st.subheader("🛒 아이템 상점")

st.write("코인을 사용해서 게임에 도움이 되는 아이템을 구매하세요!")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### ❤️")
    st.write("추가 기회")
    st.caption("20코인")
    if st.button("구매", key="buy_extra", use_container_width=True):
        buy_item("extra")

with col2:
    st.markdown("### 🔍")
    st.write("범위 힌트")
    st.caption("15코인")
    if st.button("구매", key="buy_range", use_container_width=True):
        buy_item("range")

with col3:
    st.markdown("### 🔮")
    st.write("홀짝 힌트")
    st.caption("10코인")
    if st.button("구매", key="buy_parity", use_container_width=True):
        buy_item("parity")

# 아이템 힌트 표시
if st.session_state.range_hint:
    st.info("🔍 " + st.session_state.range_hint)

if st.session_state.parity_hint:
    st.info("🔮 " + st.session_state.parity_hint)

# ==========================================
# 10. 본 게임
# ==========================================

st.divider()
st.subheader("🎲 숫자 맞히기")

st.write(
    f"**숫자 범위: 1 ~ {max_number}**"
)

# 남은 기회
remaining = max_chance - st.session_state.count

st.write("❤️ 남은 기회")

st.markdown(
    f"### {'❤️ ' * remaining}{'🖤 ' * (max_chance - remaining)}"
)

# 숫자 입력
number = st.number_input(
    "숫자를 입력하세요.",
    min_value=1,
    max_value=max_number,
    value=min(50, max_number),
    step=1,
    disabled=st.session_state.game_over
)

# 확인 버튼
if st.button(
    "🎯 확인하기",
    use_container_width=True,
    disabled=st.session_state.game_over
):

    st.session_state.count += 1

    answer = st.session_state.answer

    if number == answer:
        hint = "정답!"
        win_game()

    elif number < answer:
        hint = "UP ⬆️"
        st.session_state.result = "⬆️ UP! 더 큰 숫자입니다."

    else:
        hint = "DOWN ⬇️"
        st.session_state.result = "⬇️ DOWN! 더 작은 숫자입니다."

    # 기록 저장
    st.session_state.history.append({
        "횟수": st.session_state.count,
        "입력 숫자": number,
        "힌트": hint
    })

    # 기회 소진 확인
    if (
        st.session_state.count >= max_chance
        and number != answer
    ):
        st.session_state.game_over = True
        st.session_state.streak = 0
        st.session_state.result = (
            f"😢 게임 종료!\n\n정답은 {answer}였습니다."
        )

# 결과 표시
if st.session_state.result:
    st.subheader("📢 게임 결과")
    st.write(st.session_state.result)

# ==========================================
# 11. 입력 기록
# ==========================================

st.divider()
st.subheader("📋 나의 도전 기록")

if st.session_state.history:
    st.table(st.session_state.history)
else:
    st.write("아직 입력한 숫자가 없습니다.")

# ==========================================
# 12. 게임 종료 및 보물상자
# ==========================================

if st.session_state.game_over:

    st.divider()

    if st.session_state.chest_reward > 0:
        st.balloons()
        st.subheader("🎁 보물상자 개봉!")
        st.markdown("## 💎 🪙 ✨")
        st.success(
            f"보물상자에서 {st.session_state.chest_reward}코인을 획득했습니다!"
        )

    else:
        st.warning("다음에는 꼭 성공해 보세요!")

    st.info("🔄 다시 하기 버튼을 눌러 새로운 게임을 시작하세요.")

# ==========================================
# 13. 다시 하기
# ==========================================

st.divider()

if st.button(
    "🔄 다시 하기",
    use_container_width=True
):
    reset_game()
    st.rerun()

st.caption(
    "업다운 어드벤처 | 숫자를 찾는 모험을 계속하세요! 🎯"
)
