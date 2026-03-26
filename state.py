import streamlit as st
from game_logic import generate_board

def init_state():
    """게임을 위한 초기 상태를 st.session_state에 설정합니다."""
    if 'board' not in st.session_state:
        st.session_state.board = generate_board()
    
    if 'flipped' not in st.session_state:
        # 현재 턴에서 뒤집혀 있는 카드의 인덱스를 저장 (최대 2개)
        st.session_state.flipped = []
        
    if 'matched' not in st.session_state:
        # 짝을 맞춘 카드의 인덱스를 저장 (게임 내내 유지)
        st.session_state.matched = set()
        
    if 'preview_done' not in st.session_state:
        # 5초 카드 프리뷰 진행 여부 저장
        st.session_state.preview_done = False

def reset_game():
    """게임을 처음 상태로 초기화합니다."""
    st.session_state.board = generate_board()
    st.session_state.flipped = []
    st.session_state.matched = set()
    st.session_state.preview_done = False
