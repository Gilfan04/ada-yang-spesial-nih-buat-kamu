import streamlit as st
import time
import random

st.set_page_config(
    page_title="Happy Birthday 💖",
    page_icon="🎂",
    layout="centered"
)

# ===== SESSION STATE =====
if "chosen" not in st.session_state:
    st.session_state.chosen = False

# ===== TEMA WARNA =====
st.markdown("""
<style>
.stApp {
    background-color: #fff4ee;
}
.big-love {
    font-size: 120px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ===== HEADER =====
st.markdown("# 🎉 Selamat Ulang Tahun 🎉")
st.markdown("## 💖 Untuk Nurul Tersayang 💖")
st.markdown("---")

# ===== TAMPILAN SEBELUM PILIH =====
if not st.session_state.chosen:

    st.subheader("📜 Surat Kecil Untukmu")
    st.caption("dibaca pelan-pelan yaa 🤍")

    message = (
        "Halooo Nurul sayang cintaku duniakuuu...\n\n"
        "Selamat ulang tahun yaa cantik, aku sayaang banget sama kamu, "
        "aku harap apa yang kamu ingin capai segera kamu dapatkan.\n\n"
        "Terimakasih banyak ya sayang udah nemenin aku kurang lebih setengah tahun ini, "
        "aku harap kamu bakal terus sama aku kedepannya dan aku jadi orang yg nemenin kamu "
        "disaat kamu susah, senang, dan dikondisi apapun.\n\n"
        "Semoga kita saling tumbuh dan berkembang menjadi lebih baik ya sayangku. "
        "Aku janji aku bakal usahakan yang terbaik buat kamu sayang.\n\n"
        "Semangaat terus kuliahnya ya meski cape dan banyak tugas, "
        "jadiin aku tempat kamu cerita yang nyamam ya sayang.\n\n"
        "Jangan takut-takut terus buat masa depan kamu ya sayang, "
        "bagi cerita dan masa depan kamu sama aku biar kita bangun masa depan "
        "yang lebih cerah dan sukses ya sayang.\n\n"
        "Makasii buat semuanya ya sayaang,\n"
        "wish u all the best <3\n\n"
        "Salam hangat,\n"
        "Gilfan"
    )

    box = st.empty()
    typed = ""
    for ch in message:
        typed += ch
        box.markdown(f"> {typed}")
        time.sleep(0.01)

    st.markdown("---")
    st.markdown("## 💕 Setelah baca ini, perasaan kamu gimana? 💕")

    choice = st.radio(
        "Pilih satu yaa 🤍",
        (
            "😊 Aku senyum",
            "🥹 Aku terharu",
            "❤️ Aku ngerasa disayang banget"
        )
    )

    if choice:
        st.session_state.chosen = True
        st.experimental_rerun()

# ===== TAMPILAN SETELAH PILIH =====
else:
    st.balloons()

    st.markdown("<div class='big-love'>❤️</div>", unsafe_allow_html=True)

    for _ in range(15):
        st.markdown(
            "<div class='big-love'>" +
            random.choice(["❤️", "💖", "💗", "💞"]) +
            "</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.2)

    st.caption("selalu untukmu 🤍")
