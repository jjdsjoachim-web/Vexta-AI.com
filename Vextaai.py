import streamlit as st
import google.generativeai as genai
from streamlit_firebase_auth import FirebaseAuth

# --- 1. PAGE CONFIG ---
st.set_page_config(page_title="Vexta AI", page_icon="⚡", layout="wide")

# --- 2. FIREBASE CONFIG ---
firebase_config = {
    "apiKey": "AIzaSyAXXZRiC_WBhl6-SL6ZB4ths6ZAY7PbXVk",
    "authDomain": "vexta-43cbf.firebaseapp.com",
    "projectId": "vexta-43cbf",
    "storageBucket": "vexta-43cbf.firebasestorage.app",
    "messagingSenderId": "765477870789",
    "appId": "1:765477870789:web:8225940dd3613e87f0a4ac",
    "measurementId": "G-4M6433HT1V"
}

# --- 3. INITIALIZE AUTH ---
auth = FirebaseAuth(firebase_config)
user_info = auth.check_session()

# --- 4. APP LOGIC ---
if user_info:
    # --- SIDEBAR & LOGOUT ---
    with st.sidebar:
        st.title("Vexta Account")
        st.write(f"Logged in: **{user_info['email']}**")
        
        if st.button("-dosen't work- Log Out"):
            # 1. Kill the Firebase connection
            auth.logout_form()
            
            # 2. Kill the Streamlit session state
            st.session_state.clear()
            
            # 3. Specifically kill the 'user_info' if the library set it there
            if 'user_info' in st.session_state:
                del st.session_state['user_info']
            
            # 4. Force a full page reload
            st.rerun()
        
        st.divider()
        if st.button("Clear Chat History"):
            st.session_state.messages = []
            st.rerun()

    st.title("Vexta AI, Think Tomorrow Not Today")

    # --- GEMINI 2.5 FLASH SETUP ---
    genai.configure(api_key="AIzaSyABFY0lQ_GdP2WALDdsmeWsvXJze5BpuZ0")
    model = genai.GenerativeModel('gemini-2.5-flash')

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    if prompt := st.chat_input("Ask Vexta anything..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            try:
                response = model.generate_content(prompt)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})
            except Exception as e:
                st.error(f"AI Error: {e}")

else:
    # --- LOGIN SCREEN ---
    st.title("Vexta AI")
    st.info("Please log in with your Google account to start.")
    auth.login_form()