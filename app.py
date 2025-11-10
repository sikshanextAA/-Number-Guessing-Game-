# game_app.py

import streamlit as st
import random

# Set the title that shows up in the browser tab
st.set_page_config(page_title="Number Guessing Game")

# --- Initialize Game State ---
# This part of the code makes sure our variables are remembered.
if 'secret_number' not in st.session_state:
    # If the game hasn't started yet, create a new secret number
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = "Please enter a number to start."
    st.session_state.game_over = False

# --- Game Functions ---
def check_guess():
    """This function runs when the user submits a guess."""
    guess = st.session_state.user_guess # Get the number from the input box
    st.session_state.attempts += 1

    if guess < st.session_state.secret_number:
        st.session_state.message = f"{guess} is too low! Try again."
    elif guess > st.session_state.secret_number:
        st.session_state.message = f"{guess} is too high! Try again."
    else:
        st.session_state.message = f"🎉 Congratulations! You guessed the number {st.session_state.secret_number} in {st.session_state.attempts} attempts!"
        st.session_state.game_over = True
        st.balloons() # Add a fun celebration!

def restart_game():
    """This function resets the game to start over."""
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = "New game started! Enter a number."
    st.session_state.game_over = False

# --- Display the Website Page ---

st.title("Number Guessing Game")
st.write("I'm thinking of a number between 1 and 100.")

# Show the result of the last guess
st.info(st.session_state.message)

# If the game is NOT over, show the input box and guess button
if not st.session_state.game_over:
    st.number_input(
        "Enter your guess:",
        min_value=1,
        max_value=100,
        step=1,
        key="user_guess", # This key links the box to our code
        on_change=check_guess # Run the check_guess function when the number changes
    )
    st.write(f"Attempts: {st.session_state.attempts}")

# If the game IS over, show the "Play Again" button
else:
    st.button("Play Again", on_click=restart_game)