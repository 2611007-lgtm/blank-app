import streamlit as st

# 애플리케이션 제목
st.title("🏆 토너먼트 라운드 진행기")

# 1. 초기 데이터 및 세션 상태(Session State) 설정
if "players" not in st.session_state:
    st.session_state.players = ["A", "B", "C", "D", "E", "F"]
if "winners" not in st.session_state:
    st.session_state.winners = []

st.subheader("현재 라운드 참가자")
st.write(", ".join(st.session_state.players))

# 점수를 입력받기 위한 폼(Form) 생성
st.markdown("---")
st.subheader("📊 경기 결과 입력")

with st.form("match_form"):
    scores = {}
    
    # 2명씩 짝을 지어 경기 대진 생성
    for i in range(0, len(st.session_state.players), 2):
        player_a = st.session_state.players[i]
        player_b = st.session_state.players[i+1]
        
        st.markdown(f"### 🔥 Match: {player_a} vs {player_b}")
        col1, col2 = st.columns(2)
        
        with col1:
            scores[f"score_{player_a}"] = st.number_input(f"{player_a}의 점수", min_value=0, value=0, step=1, key=f"in_{player_a}")
        with col2:
            scores[f"score_{player_b}"] = st.number_input(f"{player_b}의 점수", min_value=0, value=0, step=1, key=f"in_{player_b}")
            
    # 제출 버튼
    submitted = st.form_submit_button("결과 확정 및 다음 단계로")

# 2. 핵심 승패 로직 처리
if submitted:
    current_winners = []
    tie_matches = []  # 동점이 발생한 매치를 기록

    for i in range(0, len(st.session_state.players), 2):
        player_a = st.session_state.players[i]
        player_b = st.session_state.players[i+1]
        
        score_a = scores[f"score_{player_a}"]
        score_b = scores[f"score_{player_b}"]
        
        if score_a > score_b:
            current_winners.append(player_a)
        elif score_b > score_a:
            current_winners.append(player_b)
        else:
            tie_matches.append((player_a, player_b))

    # 동점이 발생했을 때의 예외 처리
    if tie_matches:
        st.error("⚠️ 동점 경기가 있습니다! 승자를 가려야 다음 라운드로 진행할 수 있습니다.")
        for p1, p2 in tie_matches:
            st.warning(f"👉 {p1} vs {p2} 경기가 동점입니다. 점수를 다시 입력해주세요.")
    else:
        # 동점이 없는 경우 세션 상태의 winners 업데이트
        st.session_state.winners = current_winners
        
        st.markdown("---")
        st.subheader("🏁 라운드 결과")
        
        # 3. 결과 출력
        if len(st.session_state.winners) == 1:
            st.success(f"🎉 최종 우승자: **{st.session_state.winners[0]}**")
            
            # 리셋 버튼 제공
            if st.button("게임 초기화"):
                st.session_state.players = ["A", "B", "C", "D", "E", "F"]
                st.session_state.winners = []
                st.rerun()
        else:
            st.info("🔄 다음 라운드가 필요합니다.")
            st.write("진출자 명단:", st.session_state.winners)
            
            # 다음 라운드 진행 버튼을 누르면 winners가 다음 라운드의 players가 됨
            if st.button("다음 라운드 세팅하기"):
                st.session_state.players = st.session_state.winners
                st.session_state.winners = []
                st.rerun()