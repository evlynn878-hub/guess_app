import streamlit as st
import random
st.title("Guess the secret number(1-100)")
if "secret" not in st.session_state:#streamlit runs entire python program again when u click a button so it wipes out normal variables unless created in session state
    st.session_state.secret=random.randint(1,100)
    st.session_state.attempts=0
guess=st.number_input("Enter your guess:",1,100,50)
if st.button("Check Guess"):
    st.session_state.attempts+=1
    if guess<st.session_state.secret:
        st.warning("Too low try a bigger number")
    elif guess>st.session_state.secret:
        st.warning("Too high try a smaller number")
    else:
        st.success(f"Correct! You found {st.session_state.secret}in {st.session_state.attempts} attempts")
if st.button("New Game"):
    st.session_state.secret=random.randint(1,100)
    st.session_state.attempts=0
    st.rerun()
