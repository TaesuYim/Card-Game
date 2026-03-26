import streamlit as st
import time
from state import init_state, reset_game
from game_logic import is_match, check_game_over

def handle_click(index):
    """카드 클릭 시 호출되는 콜백 함수"""
    # 1. 만약 이미 2장이 뒤집혀 있다면? 새로 클릭하기 전에 이전 상태를 판정합니다.
    if len(st.session_state.flipped) == 2:
        idx1, idx2 = st.session_state.flipped
        if is_match(st.session_state.board, idx1, idx2):
            st.session_state.matched.update([idx1, idx2])
        # 성공/실패 여부와 무관하게 뒤집힌 목록을 비웁니다.
        st.session_state.flipped = []

    # 2. 방금 클릭한 카드를 뒤집힌 목록에 추가합니다.
    st.session_state.flipped.append(index)

def main():
    st.set_page_config(page_title="Memory Match Game", page_icon="🧩", layout="centered")
    st.title("🧩 Memory Match Game")
    
    # 1단계: 상태 초기화
    init_state()

    # 다시 시작 버튼
    if st.button("🔄 게임 다시 시작"):
        reset_game()
        st.rerun()

    board = st.session_state.board
    flipped = st.session_state.flipped
    matched = st.session_state.matched
    preview_done = st.session_state.preview_done

    st.markdown("---")

    # 시작 전 프리뷰(5초) 모드
    if not preview_done:
        st.info("👀 5초 동안 카드의 위치를 잘 기억해 보세요!")
        cols = st.columns(4)
        for i in range(16):
            col = cols[i % 4]
            # 프리뷰 동안은 모두 앞면(과일)을 보여줍니다. (클릭 불가)
            col.button(board[i], key=f"preview_{i}", disabled=True, use_container_width=True)
            
        # 5초 대기
        time.sleep(5)
        
        # 5초 뒤 프리뷰 종료 및 화면 새로고침
        st.session_state.preview_done = True
        st.rerun()
        
    else:
        st.write("같은 그림의 카드를 맞춰보세요! 두 장을 열고 난 뒤 다른 카드를 클릭하면 열려있던 카드가 닫힙니다.")
        
        # 2단계: 4x4 보드 그리기
        cols = st.columns(4)
        for i in range(16):
            col = cols[i % 4]
            
            # 이미 맞췄거나 현재 턴에 열려 있는 카드는 앞면(과일) 표시 (클릭 비활성화)
            if i in matched or i in flipped:
                col.button(board[i], key=f"card_{i}", disabled=True, use_container_width=True)
            else:
                # 아직 닫혀 있는 카드는 '?' 표시 및 콜백 연결
                col.button("❓", key=f"card_{i}", on_click=handle_click, args=(i,), use_container_width=True)

        st.markdown("---")

        # 3단계: 두 장이 열렸을 때 간단한 안내 메시지 출력
        if len(flipped) == 2:
            idx1, idx2 = flipped
            if is_match(board, idx1, idx2):
                st.success("✨ 짝을 찾았습니다! 다른 카드를 클릭해 계속하세요.")
            else:
                st.warning("❌ 다릅니다. 다른 카드를 클릭하면 켜둔 카드가 다시 닫힙니다.")

        # 4단계: 게임 종료 확인
        if check_game_over(matched):
            st.success("🎉 축하합니다! 모든 카드를 맞췄습니다!")
            # 축하 애니메이션
            st.balloons()

if __name__ == "__main__":
    main()
