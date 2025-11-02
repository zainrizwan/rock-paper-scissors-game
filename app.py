import streamlit as st
import random
import time

st.set_page_config(page_title="Rock Paper Scissors", page_icon="🎮", layout="wide")

st.title("🎮 Rock, Paper, Scissors 🪨📄✂️")
st.caption("Play against the computer — best of 5 rounds!")
st.markdown("---")

# --- Session state init ---
if "user_score" not in st.session_state:
    st.session_state.user_score = 0
if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0
if "round" not in st.session_state:
    st.session_state.round = 1
if "history" not in st.session_state:
    st.session_state.history = []
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "last_outcome" not in st.session_state:
    st.session_state.last_outcome = ""

choices = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}

# --- Layout: two columns with a bigger gap ---
col_game, col_right = st.columns([2, 1], gap="large")

with col_game:
    st.subheader("🎯 Make Your Move")
    # show proper round text (cap at 5)
    display_round = min(st.session_state.round, 5)
    st.write(f"**Round {display_round}/5**")

    # Buttons: disabled if game_over True
    col1, col2, col3 = st.columns([1, 1, 1])
    user_choice = None
    btn_disabled = st.session_state.game_over

    with col1:
        if st.button("🪨 Rock", use_container_width=True, disabled=btn_disabled):
            user_choice = "rock"
    with col2:
        if st.button("📄 Paper", use_container_width=True, disabled=btn_disabled):
            user_choice = "paper"
    with col3:
        if st.button("✂️ Scissors", use_container_width=True, disabled=btn_disabled):
            user_choice = "scissors"

    # If user clicked and game not over, play the round
    if user_choice and not st.session_state.game_over:
        # show "computer is choosing" message
        placeholder = st.empty()
        placeholder.info("💭 Computer is choosing...")
        time.sleep(1.2)

        computer_choice = random.choice(list(choices.keys()))
        placeholder.empty()

        # Determine outcome
        if user_choice == computer_choice:
            outcome_text = "🤝 It's a tie!"
        elif (
            (user_choice == "rock" and computer_choice == "scissors")
            or (user_choice == "scissors" and computer_choice == "paper")
            or (user_choice == "paper" and computer_choice == "rock")
        ):
            outcome_text = "✅ You win this round!"
            st.session_state.user_score += 1
        else:
            outcome_text = "❌ Computer wins this round!"
            st.session_state.computer_score += 1

        # store history and last outcome for a bottom banner
        entry = f"Round {display_round}: You → {choices[user_choice]} | Computer → {choices[computer_choice]} → {outcome_text}"
        st.session_state.history.append(entry)
        st.session_state.last_outcome = outcome_text

        # increment round and check for game end
        if st.session_state.round < 5:
            st.session_state.round += 1
        else:
            # finished 5th round: mark game over (do NOT increment beyond 5)
            st.session_state.game_over = True

with col_right:
    st.subheader("📊 Match Progress")
    if st.session_state.history:
        # show all history lines (you can use [-5:] to show last 5)
        for line in st.session_state.history:
            st.write(line)
    else:
        st.write("_No rounds yet_")

    st.markdown("---")
    st.write(f"**Score:** You {st.session_state.user_score} — {st.session_state.computer_score} Computer")

# --- End of match: result banner and Play Again ---
st.markdown("---")
if st.session_state.game_over:
    # Final result
    if st.session_state.user_score > st.session_state.computer_score:
        st.success("🏆 You won the match!")
    elif st.session_state.user_score < st.session_state.computer_score:
        st.error("💻 Computer won the match!")
    else:
        st.info("🤝 It's a draw overall!")

    # Play Again resets everything
    if st.button("🔁 Play Again"):
        st.session_state.user_score = 0
        st.session_state.computer_score = 0
        st.session_state.round = 1
        st.session_state.history = []
        st.session_state.game_over = False
        st.session_state.last_outcome = ""
else:
    # Show the last round's short feedback as a non-blocking info box
    if st.session_state.last_outcome:
        st.info(st.session_state.last_outcome)
