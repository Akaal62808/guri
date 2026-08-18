import streamlit as st
import time

st.set_page_config(
    page_title="For Coding Queen 👑",
    layout="centered"
)

# =====================================================
# ROYAL DARK GREEN + GOLD THEME
# =====================================================

st.markdown("""
<style>

/* ================= MAIN BACKGROUND ================= */

.stApp {
    background:
        radial-gradient(circle at top, #123D2D 0%, transparent 45%),
        linear-gradient(135deg, #02150F, #063A29, #031F17);

    color: #D4AF37;
    text-align: center;
    min-height: 100vh;
}


/* ================= TITLE ================= */

.title {
    font-size: 45px;
    font-weight: bold;
    color: #D4AF37;

    text-shadow:
        0 0 8px rgba(212,175,55,0.8),
        0 0 20px rgba(212,175,55,0.5),
        0 0 35px rgba(184,134,11,0.3);

    margin-top: 40px;
    margin-bottom: 20px;
}


/* ================= MESSAGE BOX ================= */

.message {
    font-size: 22px;
    line-height: 1.7;

    margin-top: 30px;

    background:
        linear-gradient(
            135deg,
            rgba(212,175,55,0.10),
            rgba(6,58,41,0.65)
        );

    color: #F5D76E;

    padding: 28px;

    border-radius: 20px;

    border: 1px solid rgba(212,175,55,0.45);

    box-shadow:
        0 0 15px rgba(212,175,55,0.20),
        inset 0 0 20px rgba(212,175,55,0.04);

    backdrop-filter: blur(8px);
}


/* ================= BUTTON ================= */

.stButton > button {

    background:
        linear-gradient(
            135deg,
            #FFD700,
            #D4AF37,
            #B8860B
        );

    color: #031C14;

    border: none;

    border-radius: 30px;

    font-size: 18px;
    font-weight: bold;

    padding: 10px 28px;

    box-shadow:
        0 0 10px rgba(212,175,55,0.5),
        0 0 25px rgba(212,175,55,0.25);

    transition: all 0.3s ease;
}


/* ================= BUTTON HOVER ================= */

.stButton > button:hover {

    background:
        linear-gradient(
            135deg,
            #FFF1A8,
            #FFD700,
            #D4AF37
        );

    color: #02150F;

    transform: scale(1.05);

    box-shadow:
        0 0 15px rgba(255,215,0,0.8),
        0 0 35px rgba(212,175,55,0.5);
}


/* ================= PASSWORD INPUT ================= */

.stTextInput label {
    color: #D4AF37 !important;
    font-weight: bold;
}

.stTextInput input {

    background-color: #05251B;

    color: #FFD700;

    border: 1px solid #B8860B;

    border-radius: 12px;

    text-align: center;

    box-shadow:
        0 0 8px rgba(212,175,55,0.15);
}


/* ================= INPUT FOCUS ================= */

.stTextInput input:focus {

    border: 1px solid #FFD700;

    box-shadow:
        0 0 12px rgba(255,215,0,0.5);
}


/* ================= ERROR ================= */

.stAlert {
    background-color: rgba(80, 20, 20, 0.35);
    border-radius: 12px;
}


/* ================= HIDE STREAMLIT ELEMENTS ================= */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION SETUP
# =====================================================

if "page" not in st.session_state:
    st.session_state.page = 1

if "animation_done" not in st.session_state:
    st.session_state.animation_done = False


# =====================================================
# TYPEWRITER EFFECT
# =====================================================

def typewriter(text):

    placeholder = st.empty()

    typed = ""

    for char in text:

        typed += char

        placeholder.markdown(
            '<div class="message">' +
            typed.replace("\n", "<br>") +
            '</div>',
            unsafe_allow_html=True
        )

        time.sleep(0.02)


# =====================================================
# PAGE 1 — PASSWORD
# =====================================================

if st.session_state.page == 1:

    st.markdown(
        '<div class="title">Enter Password 🔐</div>',
        unsafe_allow_html=True
    )

    password = st.text_input(
        "Enter Password",
        type="password"
    )

    if st.button("Open 🔓"):

        if password == "Guri@123":

            st.session_state.page = 2
            st.session_state.animation_done = False

            st.rerun()

        else:

            st.error("Wrong Password ❌ Try Again")


# =====================================================
# PAGE 2 — WELCOME
# =====================================================

elif st.session_state.page == 2:

    st.markdown(
        '<div class="title">Welcome 💐</div>',
        unsafe_allow_html=True
    )

    welcome_text = """Sorry 😞

Mein pehla face to face sorry feel karna chonda si but meinu lagya ki tusi mere karke hurt na ho jo...

Really sorry 🥹"""

    if not st.session_state.animation_done:

        typewriter(welcome_text)

        st.session_state.animation_done = True

    else:

        st.markdown(
            '<div class="message">' +
            welcome_text.replace("\n", "<br>") +
            '</div>',
            unsafe_allow_html=True
        )

    if st.button("Next ⏭️"):

        st.session_state.page = 3
        st.session_state.animation_done = False

        st.rerun()


# =====================================================
# PAGE 3 — SMILE MESSAGE
# =====================================================

elif st.session_state.page == 3:

    st.markdown(
        '<div class="title">Sorry🥹</div>',
        unsafe_allow_html=True
    )

    thank_text = """Meinu pta hai ki tusi mere karke te mere friends krke hurt hoye si..

Oode layi dil toh sorry"""

    if not st.session_state.animation_done:

        typewriter(thank_text)

        st.session_state.animation_done = True

    else:

        st.markdown(
            '<div class="message">' +
            thank_text.replace("\n", "<br>") +
            '</div>',
            unsafe_allow_html=True
        )

    if st.button("Next Page ⏭️"):

        st.session_state.page = 4
        st.session_state.animation_done = False

        st.rerun()


# =====================================================
# PAGE 4 — BEST OF LUCK
# =====================================================

elif st.session_state.page == 4:

    st.markdown(
        '<div class="title">✨ Best Wishes ✨</div>',
        unsafe_allow_html=True
    )

    sorry_text = """🌸 Best of Luck for Your Future ✨
 Best of luck for your bright future. Tusi avdi life vich jaldi toh jaldi success hovoge.
Te haan sach tusi smile karde reha karo smile krde tusi cute lagde ho..

I request hai tusi porani gal bhul ke friendship karoge please
 
"""

    if not st.session_state.animation_done:

        typewriter(sorry_text)

        st.session_state.animation_done = True

    else:

        st.markdown(
            '<div class="message">' +
            sorry_text.replace("\n", "<br>") +
            '</div>',
            unsafe_allow_html=True
        )

    if st.button("Next ⏭️"):

        st.session_state.page = 5
        st.session_state.animation_done = False

        st.rerun()


# =====================================================
# PAGE 5 — SMILE
# =====================================================

elif st.session_state.page == 5:

    st.markdown(
        '<div class="title">Once Again 💫</div>',
        unsafe_allow_html=True
    )

    miss_text = """Sorry 🙂
Ones again  really sorry
"""

    if not st.session_state.animation_done:

        typewriter(miss_text)

        st.session_state.animation_done = True

    else:

        st.markdown(
            '<div class="message">' +
            miss_text.replace("\n", "<br>") +
            '</div>',
            unsafe_allow_html=True
        )
