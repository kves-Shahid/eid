import streamlit as st
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="🌸 Amaris Eid Protocol", page_icon="🌙", layout="centered")

# --- STATE MANAGEMENT ---
if 'stage' not in st.session_state:
    st.session_state.stage = 0

# ==========================================
# STAGE 0: IMMEDIATE WELCOME & THE GATE
# ==========================================
if st.session_state.stage == 0:
    st.title("🌙 Eid Mubarak!")
    st.subheader("Welcome to your personalized console.")
    
    st.write("I know you are buried in assignments, logic, and loops, but I wanted to execute this special protocol for you.")
    st.write("Before you can access your gift, you must decrypt the secure connection.")
    st.divider()
    
    command = st.text_input("C:\\Users\\Guest> Type access command (Hint: ./open_gift):")
    
    if command.strip() == "./open_gift":
        with st.spinner("Decrypting connection..."):
            time.sleep(1.5)
        st.session_state.stage = 1 
        st.rerun() 
    elif command:
        st.error("Invalid command. Access denied.")

# ==========================================
# STAGE 1: THE LOGIC PUZZLE
# ==========================================
elif st.session_state.stage == 1:
    st.header("🖥️ Security Verification")
    
    st.write("To unlock your letter, you must solve this logic puzzle.")
    st.write("Amaris wants to divide exactly **W** Taka among her **3** younger cousins. To avoid arguments, she insists that *each* cousin must receive a strictly **even** amount of Taka (and no one gets 0 Taka).")
    st.write("Given **W**, your logic should output `YES` if it's possible to divide the money this way, and `NO` otherwise.")
    
    st.info("**Examples:**\n* Input: `8`  -> Output: `YES` *(Can be divided into 2, 2, 4)*\n* Input: `5`  -> Output: `NO`")
    
    st.divider()
    st.subheader("⚠️ Final Test Case")
    answer = st.text_input("What will your code output for **Input: 4** ? (Type YES or NO):")
    
    if st.button("Submit Answer"):
        if answer.strip().upper() == "NO":
            st.success("Correct! Final authorization granted.")
            time.sleep(1.5)
            st.session_state.stage = 2 
            st.rerun()
        elif answer:
            st.error("Wrong answer. Check your logic! (Hint: What is the smallest sum of three even numbers > 0?)")

# ==========================================
# STAGE 2: THE REVEAL & EIDI REQUEST
# ==========================================
elif st.session_state.stage == 2:
    st.balloons() 
    
    st.title("🌙 EID MUBARAK! ✨")
    
    st.write("**You did it! Your logic is flawless.**")
    st.write("It is truly impressive to see how quickly you are mastering your new programming language.")
    st.write("This interface was custom-coded entirely for you, because you deserve bug-free happiness and infinite joy today. Have a beautiful, joyful Eid with your family and loved ones.")
    
    st.divider()
    
    st.subheader("🎁 Claim Your Eidi Reward")
    st.write("As the ultimate reward for passing the logic test, you have officially earned **one (1) unconditional Eidi request** from me.")
    
    # The new instruction to talk to you directly
    st.success("To claim your Eidi, just take a screenshot of this page and send it to me, or let me know what you want when we talk next! 😉")