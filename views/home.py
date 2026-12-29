from io import BytesIO
import streamlit as st
from PIL import Image

from services.detector import detect_objects

st.title("Home")
st.write("Welcome to the app.")


uploaded_file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg", "webp"], key="file_upload")

if uploaded_file is not None:
    raw_bytes = uploaded_file.getvalue()
    original = Image.open(BytesIO(raw_bytes)).convert("RGB")

    # Reset saved detection output if the user uploads a different file
    if st.session_state.get("source_name") != uploaded_file.name:
        st.session_state["source_name"] = uploaded_file.name
        st.session_state["source_bytes"] = raw_bytes
        st.session_state.pop("annotated_img", None)
        st.session_state.pop("detections", None)

    left, right = st.columns([2, 1], gap="large")

    with right:
        with st.container(border=True):
            st.subheader("Detection")
            st.caption(f"Size: {original.size[0]} x {original.size[1]}")
            conf = st.slider("Confidence", 0.1, 0.9, 0.25, 0.05)

            if st.button("Detect Objects", key="detect_obj_button", type="primary", width="stretch"):
                with st.spinner("Detecting objects..."):
                    annotated, detections = detect_objects(raw_bytes, conf=conf)
                    st.session_state["annotated_img"] = annotated
                    st.session_state["detections"] = detections

            detections = st.session_state.get("detections")
            if detections is not None:
                st.dataframe(detections, width="stretch", hide_index=True)

    with left:
        with st.container(border=True, key="preview_box"):
            display_img = st.session_state.get("annotated_img", original)
            caption = "Detected Objects" if "annotated_img" in st.session_state else uploaded_file.name
            st.image(display_img, caption=caption, width="stretch")
else:
    st.info("Upload an image to get started.")
