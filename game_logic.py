import random

# 사용할 8쌍의 카드 (과일 이모지 활용)
CARDS = ['🍎', '🍌', '🍇', '🍉', '🍓', '🍒', '🥭', '🍍']

def generate_board():
    """4x4 크기에 맞는 16장의 카드를 섞어서 리스트로 반환합니다."""
    deck = CARDS * 2
    random.shuffle(deck)
    return deck

def is_match(board, idx1, idx2):
    """두 인덱스에 해당하는 카드가 같은지 확인합니다."""
    return board[idx1] == board[idx2]

def check_game_over(matched_set, total_cards=16):
    """모든 카드를 맞췄는지 확인합니다."""
    return len(matched_set) == total_cards
