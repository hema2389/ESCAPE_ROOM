import streamlit as st
import random

st.set_page_config(page_title="Escape Room", page_icon="🎮")

if "lives" not in st.session_state:
    st.session_state.lives = 3

if "badges" not in st.session_state:
    st.session_state.badges = []

if "secret" not in st.session_state:
    st.session_state.secret = "hard"

if "number" not in st.session_state:
    st.session_state.number = random.randint(1,5)

st.title("🎮 Python Escape Room")

st.write("Solve the puzzles to escape!")

st.success(f"❤️ Lives : {st.session_state.lives}")

st.info("🏅 Badges : " + ", ".join(st.session_state.badges)
        if st.session_state.badges else "🏅 No badges yet")

door = st.selectbox(
    "Choose a Door",
    [
        "Door 1 - Math",
        "Door 2 - Word",
        "Door 3 - Lucky Number"
    ]
)

# ------------------
# Door 1
# ------------------

if door=="Door 1 - Math":

    ans = st.number_input(
        "What is 7 × 6 + 8 ?",
        step=1
    )

    if st.button("Submit Math"):

        if ans==50:

            st.success("Door Unlocked!")

            st.session_state.badges.append(
                random.choice(
                    ["Logic Master","Math Whiz"]
                )
            )

        else:

            st.error("Wrong!")

            st.session_state.lives-=1


# ------------------
# Door 2
# ------------------

elif door=="Door 2 - Word":

    guess = st.text_input(
        "Guess the 4-letter word"
    )

    if st.button("Check Word"):

        secret="hard"

        bulls=0
        cows=0

        correct=[]

        for i in range(min(len(guess),4)):

            if guess[i]==secret[i]:

                bulls+=1
                correct.append(guess[i])

        others=set(guess)-set(correct)

        if any(c in others for c in secret):

            cows=1

        st.write(f"🐂 Bulls : {bulls}")

        st.write(f"🐄 Cows : {cows}")

        if bulls==4:

            st.success("Door Unlocked!")

            st.session_state.badges.append(
                random.choice(
                    ["Pattern Pro","Code Breaker"]
                )
            )

        else:

            st.session_state.lives-=1


# ------------------
# Door 3
# ------------------

else:

    num = st.number_input(
        "Guess the number (1-5)",
        min_value=1,
        max_value=5
    )

    if st.button("Guess"):

        if num==st.session_state.number:

            st.success("Correct!")

            st.session_state.badges.append(
                random.choice(
                    ["Lucky Star","Risk Taker"]
                )
            )

            st.session_state.number=random.randint(1,5)

        else:

            st.error("Wrong!")

            st.session_state.lives-=1


if st.session_state.lives<=0:

    st.error("💀 Game Over!")

    if st.button("Restart"):

        st.session_state.lives=3

        st.session_state.badges=[]

        st.session_state.number=random.randint(1,5)

        st.rerun()