import streamlit as st
import time
from PIL import Image

# ---------------- CONFIGURATION ---------------- #
st.set_page_config(
    page_title="Happy 25th Anniversary!",
    page_icon="💍",
    layout="centered"
)

# ---------------- CUSTOM CSS ---------------- #
# This hides standard Streamlit elements and adds a romantic background
st.markdown("""
    <style>
    .stApp {
        background-image: linear-gradient(to right top, #fdfbfb, #ebedee);
    }
    .big-font {
        font-size:50px !important;
        font-family: 'Brush Script MT', cursive;
        color: #C0C0C0; /* Silver for 25th */
        text-shadow: 2px 2px 4px #000000;
        text-align: center;
    }
    .medium-font {
        font-size:30px !important;
        font-family: 'Helvetica', sans-serif;
        color: #880808; /* Deep Red */
        text-align: center;
    }
    .message {
        font-size: 20px;
        text-align: center;
        font-style: italic;
        color: #333333;
    }
    </style>
    """, unsafe_allow_html=True)

# ---------------- SIDEBAR (Music/Controls) ---------------- #
with st.sidebar:
    st.header("🎵 Mood Settings")
    st.write("Play their favorite song in the background!")
    # You can upload an mp3 file here if you run this locally
    # st.audio("their_song.mp3", format='audio/mp3') 
    st.write("*(Add a Spotify link or upload an MP3 file in the code)*")

# ---------------- MAIN PAGE ---------------- #

# 1. THE SURPRISE TRIGGER
# Using session state to ensure balloons run only once per load or on refresh
if 'balloons_shown' not in st.session_state:
    st.session_state.balloons_shown = False

def celebration_effect():
    st.balloons()
    time.sleep(1)
    st.snow() # Adds a magical glitter effect

# Trigger effect immediately on page load
if not st.session_state.balloons_shown:
    celebration_effect()
    st.session_state.balloons_shown = True

# 2. HEADER
st.markdown('<p class="big-font">Happy 25th Anniversary!</p>', unsafe_allow_html=True)
st.markdown('<p class="medium-font">Mom & Dad</p>', unsafe_allow_html=True)

st.write("---")

# 3. PHOTO MEMORY LANE (Placeholders)
col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://placekitten.com/200/200", caption="The Beginning (1999)") # Replace with their wedding photo
with col2:
    st.image("https://placekitten.com/201/201", caption="Building a Life") # Replace with family photo
with col3:
    st.image("https://placekitten.com/202/202", caption="25 Years Strong") # Replace with current photo

st.write("---")

# 4. THE HEARTFELT MESSAGE
st.markdown('<div class="message">', unsafe_allow_html=True)
st.write("""
To the couple who taught me the meaning of love. 
25 years of togetherness is a silver milestone that reflects a golden bond.
May your love continue to grow with each passing year.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.write("##") # Spacer

# 5. THE GIFT REVEAL
st.header("🎁 A Special Surprise for You")
st.write("Click the button below to open your present...")

if st.button("Click to Unwrap Gift 🎀"):
    st.balloons() # More balloons!
    
    # --- ENTER YOUR GIFT DETAILS HERE ---
    st.success("🎉 SURPRISE! 🎉")
    st.subheader("We are going to [Insert Destination/Dinner]!")
    
    # Example: Embedding a YouTube video (e.g., a video montage you made)
    # st.video("https://www.youtube.com/watch?v=YOUR_VIDEO_LINK")
    
    # Example: Displaying a voucher image
    # st.image("voucher.jpg") 
    
    st.write("I love you both so much! Happy Silver Jubilee!")

# 6. FOOTER
st.write("---")
st.caption("Made with ❤️ by [Your Name]")
