import streamlit as st
import pandas as pd
import plotly.express as px
import tensorflow as tf
import numpy as np
import json
from PIL import Image

st.set_page_config(page_title="GreenSight Nexus", page_icon="🌿", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #f5f7f0; }
.block-container { padding-top: 2rem; max-width: 1180px; }
h1,h2,h3 { font-family: 'Manrope', sans-serif; color: #183d2b; }
.hero { background: linear-gradient(120deg,#163e2b,#367451); padding: 2.4rem; border-radius: 24px; color: white; }
.hero h1 { color: white; font-size: 2.55rem; line-height: 1.15; margin-bottom: .6rem; }
.hero p { color: #e2efe5; font-size: 1.05rem; max-width: 700px; }
.eyebrow { color:#b9d9c0; font-weight:700; letter-spacing:2px; font-size:.75rem; }
.panel { background:white; border:1px solid #e3eadd; padding:1.25rem; border-radius:18px; }
.metric { background:#e9f1e7; border-radius:16px; padding:1rem 1.2rem; }
.small-muted { color:#637467; font-size:.9rem; }
div.stButton > button { background:#23623e; color:white; border:0; border-radius:12px; padding:.55rem 1rem; font-weight:700; }
div.stButton > button:hover { background:#174b2e; color:white; }
[data-testid="stSidebar"] { background:#edf3e9; }
</style>
""", unsafe_allow_html=True)

PAGES = ["Home", "Tree Health AI", "Urban Green Intelligence", "Insights", "About"]
@st.cache_resource
def load_tree_model():
    model = tf.keras.models.load_model("greensight_final (1).keras")

    with open("class_names.json", "r") as f:
        class_names = json.load(f)

    return model, class_names
if "page" not in st.session_state:
    st.session_state.page = "Home"

with st.sidebar:
    st.markdown("## 🌿 GreenSight Nexus")
    st.caption("AI-powered tree & urban green intelligence")
    st.divider()
    for p in PAGES:
        if st.button(("⌂  " if p=="Home" else "✦  ") + p, key="nav_"+p, use_container_width=True):
            st.session_state.page = p
            st.rerun()
    st.divider()
    st.caption("A student-led environmental AI project")
    st.caption("SDG 11 · SDG 13 · SDG 15")

page = st.session_state.page

def heading(kicker, title, desc):
    st.caption(kicker.upper())
    st.title(title)
    st.write(desc)

if page == "Home":
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">🌱 INTELLIGENCE FOR A GREENER TOMORROW</div>
      <h1>See the health of our trees.<br>Understand the green spaces around us.</h1>
      <p>GreenSight Nexus brings tree-leaf image analysis and urban environmental insights together in one student-built platform.</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.subheader("Explore the platform")
    a,b = st.columns(2, gap="large")
    with a:
        st.markdown('<div class="panel"><h3>🌳 Tree Health AI</h3><p>Upload a leaf photograph and, once the image model is trained, check for visible signs of possible health problems.</p><span class="small-muted">Computer vision · Image classification</span></div>', unsafe_allow_html=True)
        if st.button("Open Tree Health AI →", use_container_width=True):
            st.session_state.page="Tree Health AI"; st.rerun()
    with b:
        st.markdown('<div class="panel"><h3>🏙️ Urban Green Intelligence</h3><p>Explore environmental indicators and calculate a transparent Green Priority Score for an area.</p><span class="small-muted">Environmental data · Regression · Classification</span></div>', unsafe_allow_html=True)
        if st.button("Open Urban Green Intelligence →", use_container_width=True):
            st.session_state.page="Urban Green Intelligence"; st.rerun()
    st.write("")
    st.subheader("The three goals behind our work")
    x,y,z = st.columns(3)
    x.markdown("**🌳 SDG 15**  \nLife on Land")
    y.markdown("**🏙️ SDG 11**  \nSustainable Cities and Communities")
    z.markdown("**🌍 SDG 13**  \nClimate Action")
    st.info("Prototype note: the website interface is ready to explore. The trained AI models will be connected in the next development stage.")

elif page == "Tree Health AI":
    heading("COMPUTER VISION MODULE", "Tree Health AI", "Upload a clear photograph of a tree leaf to prepare it for image analysis.")
    left,right = st.columns([1.1, .9], gap="large")
    with left:
        uploaded = st.file_uploader("Upload a leaf image", type=["jpg","jpeg","png"])
        if uploaded:
            img = Image.open(uploaded).convert("RGB")
            st.image(img, caption="Uploaded leaf photograph", use_container_width=True)
            st.success("Image uploaded successfully.")
            st.warning("The trained classification model is not connected yet, so this prototype does not generate a health prediction.")
        else:
            st.markdown('<div class="panel"><h3>📷 Image upload</h3><p class="small-muted">Choose a JPG or PNG image of one leaf. Good lighting and a clear, focused image will help the future model.</p></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><h3>How the analysis will work</h3><ol><li>Image is uploaded.</li><li>Image preprocessing prepares it for the model.</li><li>A trained classifier predicts a supported category.</li><li>The result is shown with limitations and guidance.</li></ol></div>', unsafe_allow_html=True)
        st.caption("Planned first model: Healthy vs. Possible Health Problem.")
        st.caption("Important: a leaf image can show visible symptoms, but cannot confirm every tree disease.")

elif page == "Urban Green Intelligence":
    heading("ENVIRONMENTAL DATA MODULE", "Urban Green Intelligence", "Enter sample environmental indicators to explore how an area's green-priority score can be calculated.")
    st.info("This is a transparent prototype scoring tool. It is not yet an ML prediction and does not represent live city measurements.")
    c1,c2 = st.columns(2)
    with c1:
        area = st.text_input("Area name", "Sample Urban Zone")
        temperature = st.slider("Average temperature (°C)", 15, 45, 34)
        tree_cover = st.slider("Tree cover (%)", 0, 100, 18)
    with c2:
        pollution = st.select_slider("Air pollution level", options=["Low","Moderate","High","Very high"], value="High")
        green_space = st.slider("Accessible green space (%)", 0, 100, 22)
    pollution_points = {"Low":10,"Moderate":35,"High":70,"Very high":90}[pollution]
    heat_points = min(100, max(0, (temperature-20)*4))
    tree_need = 100-tree_cover
    green_need = 100-green_space
    score = round(.25*heat_points + .35*tree_need + .25*pollution_points + .15*green_need)
    category = "High priority" if score >= 65 else ("Moderate priority" if score >= 40 else "Lower priority")
    if st.button("Calculate prototype score"):
        st.markdown("### Result")
        m1,m2 = st.columns(2)
        m1.metric("Green Priority Score", f"{score}/100")
        m2.metric("Priority category", category)
        st.progress(score/100)
        st.write(f"**Area:** {area or 'Unnamed area'}")
        recs=[]
        if temperature >= 32: recs.append("Assess opportunities for shade and heat-resilient tree planting.")
        if tree_cover < 25: recs.append("Review locations where additional tree cover may be beneficial.")
        if pollution in ["High","Very high"]: recs.append("Prioritise green buffers alongside broader pollution-reduction measures.")
        if green_space < 25: recs.append("Improve equitable access to parks and small neighbourhood green spaces.")
        if not recs: recs.append("Continue protecting existing trees and monitoring environmental indicators.")
        st.markdown("**Suggested actions to investigate**")
        for r in recs: st.write("• " + r)
        st.caption("Illustrative weighted formula: heat 25%, low tree cover 35%, pollution 25%, low green-space access 15%. We will document and validate the formula before final submission.")

elif page == "Insights":
    heading("PROJECT INSIGHTS", "Explore the indicators", "A simple view of the kinds of environmental indicators the project intends to study.")
    st.write("The chart below is illustrative and uses example values only—not measured city data.")
    df = pd.DataFrame({"Indicator":["Tree cover","Green-space access","Heat pressure","Pollution pressure"],"Example index":[18,22,72,70]})
    fig = px.bar(df, x="Indicator", y="Example index", range_y=[0,100], title="Illustrative environmental indicator values")
    fig.update_layout(plot_bgcolor="white", paper_bgcolor="white", font_color="#244332")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("The final version will use traceable online datasets with clearly stated locations, dates and units.")

else:
    heading("ABOUT THE PROJECT", "Technology with an environmental purpose", "GreenSight Nexus is a student project exploring how AI and environmental data can support urban greenery.")
    st.subheader("Project objectives")
    st.write("- Explore visible signs of tree-leaf health using image classification.")
    st.write("- Study urban environmental indicators linked to heat and access to greenery.")
    st.write("- Use regression and classification on a suitable, documented dataset.")
    st.write("- Communicate results responsibly, including model limitations.")
    st.subheader("Planned technology")
    st.write("Python · Streamlit · TensorFlow/Keras · Scikit-learn · Pandas · Plotly · OpenCV")
    st.subheader("Responsible use")
    st.write("Predictions will depend on the quality and coverage of training data. The system is an educational decision-support prototype, not a substitute for an arborist or environmental authority.")
