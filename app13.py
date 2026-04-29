import streamlit as st
import pickle

# Language Detection

model = pickle.load(open('mln_model.pkl', 'rb'))
cv = pickle.load(open('count_v.pkl', 'rb'))


# Set page config for a better look
st.set_page_config(
    page_title="Language Detector",
    page_icon="🌍",
    layout="wide",
)

# Custom CSS for attractiveness (optional, enhances visuals)
st.markdown("""
    <style>
    .main { background-color: black; }
    .stTextArea textarea { border-radius: 10px; }
    .stButton button { background-color: darkgreen; color: white; border-radius: 10px; }
    .result-box { padding: 20px; border-radius: 10px; border: 1px solid #4CAF50; }
    </style>
""", unsafe_allow_html=True)

# taget label
dic = {
 0 : 'Arabic',
 1 : 'Chinese',
 2 : 'Dutch',
 3 : 'English',
 4 : 'Estonian',
 5 : 'French',
 6 : 'Hindi',
 7 : 'Indonesian',
 8 : 'Japanese',
 9 : 'Korean',
 10 : 'Latin',
 11 : 'Persian',
 12 : 'Portugese',
 13 : 'Pushto',
 14 : 'Romanian',
 15 : 'Russian',
 16 : 'Spanish',
 17 : 'Swedish',
 18 : 'Tamil',
 19 : 'Thai',
 20 : 'Turkish',
 21 : 'Urdu'
}

# Language detect function
def detect_language(text):
    transform_text = cv.transform([text])
    prediction = model.predict(transform_text)[0]
    return prediction

# Title and description
st.title("🌍 Language Detector")
st.markdown("Enter text below to detect its language. Support 20+ language")

# Sidebar for settings

max_chars = st.sidebar.slider("Max Input Characters", 100, 5000, 1000)

# Main input area
text_input = st.text_area(
    "Enter your text here:",
    height=150,
    max_chars=max_chars,
    placeholder="Type or paste text in any language..."
)

# Detection button
if st.button("🔍 Detect Language"):
    if text_input:
        try:
            result = detect_language(text_input)
            for indx, value in dic.items():
                if result == indx:
                    st.markdown(f"""
                        <div class="result-box">
                            <h3>🎯 Detected Language: {value}</h3>
                        
                        </div>
                    """, unsafe_allow_html=True)
                
            
        except Exception:
            st.error("❌ Unable to detect language. Please enter more text or try different content.")
    else:
        st.warning("⚠️ Please enter some text to detect.")


