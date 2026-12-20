import streamlit as st
import random
import string

# ==========================================
# HANGMAN - THE ULTIMATE WORD CHALLENGE
# ==========================================

st.set_page_config(
    page_title="Hangman - Word Challenge",
    page_icon="🎮",
    layout="wide"
)

# ==========================================
# 1. WORD DATABASE
# ==========================================

WORDS = {
    "Animals": {
        "Easy": ["TIGER", "LION", "ZEBRA", "HORSE", "SNAKE"],
        "Medium": ["ELEPHANT", "GIRAFFE", "DOLPHIN", "KANGAROO"],
        "Hard": ["CHIMPANZEE", "CROCODILE", "RHINOCEROS"]
    },

    "Fruits": {
        "Easy": ["APPLE", "MANGO", "GRAPE", "LEMON"],
        "Medium": ["PINEAPPLE", "WATERMELON", "STRAWBERRY"],
        "Hard": ["POMEGRANATE", "BLACKBERRY", "PASSIONFRUIT"]
    },

    "Countries": {
        "Easy": ["INDIA", "CHINA", "JAPAN", "NEPAL"],
        "Medium": ["PAKISTAN", "GERMANY", "CANADA", "BRAZIL"],
        "Hard": ["SWITZERLAND", "ARGENTINA", "AUSTRALIA"]
    },

    "Sports": {
        "Easy": ["CRICKET", "TENNIS", "HOCKEY"],
        "Medium": ["FOOTBALL", "BADMINTON", "VOLLEYBALL"],
        "Hard": ["GYMNASTICS", "BASKETBALL", "TABLETENNIS"]
    },

    "Technology": {
        "Easy": ["MOUSE", "PHONE", "ROBOT"],
        "Medium": ["COMPUTER", "KEYBOARD", "INTERNET"],
        "Hard": ["PROGRAMMING", "ALGORITHM", "ARTIFICIAL"]
    }
}

# ==========================================
# 2. HANGMAN DRAWING
# ==========================================

HANGMAN = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,

    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,

    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,

    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,

    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,

    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,

    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

# ==========================================
# 3. INITIALIZE GAME DATA
# ==========================================

if "word" not in st.session_state:

    st.session_state.word = random.choice(
        WORDS["Animals"]["Easy"]
    )

    st.session_state.guessed = set()
    st.session_state.wrong = set()
    st.session_state.status = "playing"

    st.session_state.score = 0
    st.session_state.high_score = 0

    st.session_state.category = "Animals"
    st.session_state.difficulty = "Easy"

# ==========================================
# 4. START NEW GAME
# ==========================================

def new_game(category, difficulty):

    st.session_state.word = random.choice(
        WORDS[category][difficulty]
    )

    st.session_state.guessed = set()
    st.session_state.wrong = set()

    st.session_state.status = "playing"
    st.session_state.score = 0

    st.session_state.category = category
    st.session_state.difficulty = difficulty

# ==========================================
# 5. GUESS LETTER FUNCTION
# ==========================================

def guess_letter(letter):

    if st.session_state.status != "playing":
        return

    if letter in st.session_state.guessed:
        return

    st.session_state.guessed.add(letter)

    word = st.session_state.word

    if letter in word:

        st.session_state.score += 10

        # Check if the complete word is guessed
        if set(word).issubset(st.session_state.guessed):

            st.session_state.status = "won"
            st.session_state.score += 50

    else:

        st.session_state.wrong.add(letter)

        st.session_state.score = max(
            0,
            st.session_state.score - 5
        )

        # Check remaining chances
        if len(st.session_state.wrong) >= 6:

            st.session_state.status = "lost"

    # Update highest score
    st.session_state.high_score = max(
        st.session_state.high_score,
        st.session_state.score
    )

# ==========================================
# 6. SIDEBAR SETTINGS
# ==========================================

st.sidebar.title("🎮 Game Settings")

category = st.sidebar.selectbox(
    "Choose Category",
    list(WORDS.keys())
)

difficulty = st.sidebar.selectbox(
    "Choose Difficulty",
    ["Easy", "Medium", "Hard"]
)

st.sidebar.divider()

if st.sidebar.button(
    "🔄 Start New Game",
    use_container_width=True
):

    new_game(category, difficulty)
    st.rerun()

with st.sidebar.expander("📖 How to Play"):

    st.write("""
    1. Select a category.
    2. Select a difficulty level.
    3. Guess the hidden word.
    4. Click alphabet buttons.
    5. You have 6 wrong chances.
    6. Guess the complete word to win!

    **Scoring:**

    - Correct letter: +10 points
    - Wrong letter: -5 points
    - Winning bonus: +50 points
    """)

st.sidebar.divider()

st.sidebar.caption(
    "Made with Python and Streamlit"
)

# ==========================================
# 7. MAIN GAME HEADER
# ==========================================

st.title("🎮 HANGMAN")

st.subheader("THE ULTIMATE WORD CHALLENGE")

st.write(
    "Test your vocabulary, guess the hidden word and win!"
)

st.divider()

# ==========================================
# 8. SCOREBOARD
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "🏆 Score",
        st.session_state.score
    )

with col2:

    st.metric(
        "⭐ High Score",
        st.session_state.high_score
    )

with col3:

    st.metric(
        "❤️ Lives Left",
        6 - len(st.session_state.wrong)
    )

with col4:

    st.metric(
        "📚 Category",
        st.session_state.category
    )

st.divider()

# ==========================================
# 9. MAIN GAME AREA
# ==========================================

left, right = st.columns(2)

wrong_count = len(st.session_state.wrong)

with left:

    st.subheader("🪢 Hangman Board")

    st.code(
        HANGMAN[wrong_count],
        language=None
    )

    st.progress(
        wrong_count / 6,
        text=f"Wrong guesses: {wrong_count}/6"
    )

    if st.session_state.wrong:

        st.error(
            "Wrong Letters: "
            + ", ".join(sorted(st.session_state.wrong))
        )

    else:

        st.success(
            "No wrong guesses yet! Keep going."
        )

with right:

    st.subheader("🔤 Guess the Word")

    word = st.session_state.word

    display_word = " ".join(
        letter if letter in st.session_state.guessed else "_"
        for letter in word
    )

    st.title(display_word)

    st.info(
        f"Category: {st.session_state.category}"
        f" | Difficulty: {st.session_state.difficulty}"
    )

# ==========================================
# 10. RESULT SCREEN
# ==========================================

if st.session_state.status == "won":

    st.balloons()

    st.success("🎉 CONGRATULATIONS! YOU WON!")

    st.subheader(
        f"The correct word was: {word}"
    )

    st.write(
        "You guessed the word successfully!"
    )

elif st.session_state.status == "lost":

    st.error("😢 GAME OVER!")

    st.subheader(
        f"The correct word was: {word}"
    )

    st.write(
        "Better luck next time!"
    )

# ==========================================
# 11. ALPHABET BUTTONS
# ==========================================

st.divider()

st.subheader("⌨️ Choose a Letter")

if st.session_state.status == "playing":

    letters = string.ascii_uppercase

    for row_start in range(0, 26, 7):

        row_letters = letters[row_start:row_start + 7]

        columns = st.columns(7)

        for col, letter in zip(columns, row_letters):

            with col:

                st.button(
                    letter,
                    key=f"letter_{letter}",
                    use_container_width=True,
                    disabled=letter in st.session_state.guessed,
                    on_click=guess_letter,
                    args=(letter,)
                )

else:

    st.info(
        "Game finished! Start a new game to play again."
    )

    if st.button("🎮 Play Again", use_container_width=True):

        new_game(
            st.session_state.category,
            st.session_state.difficulty
        )

        st.rerun()

# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "🎮 HANGMAN WORD CHALLENGE | Created with Python"
)