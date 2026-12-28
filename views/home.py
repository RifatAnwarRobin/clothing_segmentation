from io import BytesIO
import streamlit as st
from PIL import Image

st.title("Home")
st.write("Welcome to the app.")


uploaded_file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg", "webp"], key="file_upload")

if uploaded_file is not None:
    raw_bytes = uploaded_file.getvalue()
    image = Image.open(BytesIO(raw_bytes))

    left, right = st.columns([2, 1], gap="large")

    with left:
        with st.container(border=True, key="preview_box"):
            st.image(image, caption=uploaded_file.name, use_container_width=True)

    with right:
        with st.container(border=True):
            st.subheader("Detection")
            st.caption(f"Size: {image.size[0]} x {image.size[1]}")

            run_detection = st.button(
                "Detect Objects",
                key="detect_obj_button",
                type="primary",
                use_container_width=True,
            )

            if run_detection:
                st.session_state["detection_image_bytes"] = raw_bytes
                
                # Placeholder for your detector output:
                
                # boxes, annotated_img = run_model(image)
                st.info("Ready to wire your model here.")
else:
    with st.container(border=True):
        st.caption("Upload an image to preview it and run object detection.")
