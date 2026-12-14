
import streamlit as st
import numpy as np
from PIL import Image

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="PixelLab | Image Processing",
    page_icon="🖼️",
    layout="wide"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #FFFFFF;
}

.subtitle {
    color: #A0A8B5;
    font-size: 15px;
}

.section-title {
    color: #60A5FA;
    font-size: 23px;
    font-weight: 700;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

[data-testid="stMetricLabel"] {
    color: #A0A8B5 !important;
}

[data-testid="stMetric"] {
    background: #191F2B;
    border: 1px solid #303849;
    padding: 15px;
    border-radius: 12px;
}

h3 {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# HEADER
# ----------------------------------

st.markdown(
    '<div class="main-title">🖼️ PixelLab</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Digital Image Processing Simulator | '
    'Explore, Analyze and Process Images'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ----------------------------------
# MODULE 1: IMAGE VIEWER
# ----------------------------------

st.markdown(
    '<div class="section-title">'
    '01 / Digital Image Viewer</div>',
    unsafe_allow_html=True
)

st.write(
    "Upload your image to begin exploring digital image processing."
)

# ----------------------------------
# IMAGE UPLOAD
# ----------------------------------

with st.container(border=True):

    st.subheader("📤 Upload Your Image")

    st.write(
        "Drag and drop your image or browse files from your computer."
    )

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

# ----------------------------------
# IMAGE PROCESSING
# ----------------------------------

if uploaded_file is not None:

    # Read uploaded image
    image = Image.open(uploaded_file)

    # Convert image to RGB
    rgb_image = image.convert("RGB")

    # Convert image to NumPy array
    img_array = np.array(rgb_image)

    # Get image dimensions
    height, width, channels = img_array.shape

    # Get file size
    file_size = uploaded_file.size / 1024

    # ----------------------------------
    # FILE INFORMATION
    # ----------------------------------

    st.success("Image uploaded successfully!")

    st.subheader("📊 Image Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("File Name", uploaded_file.name)

    with col2:
        st.metric("Image Format", image.format or "Unknown")

    with col3:
        st.metric("File Size", f"{file_size:.2f} KB")

    # ----------------------------------
    # ORIGINAL RGB IMAGE
    # ----------------------------------

    st.divider()

    st.subheader("🎨 Original RGB Image")

    st.image(
        rgb_image,
        caption="Original Uploaded Image (RGB)",
        use_container_width=True
    )

    # ----------------------------------
    # IMAGE DIMENSIONS
    # ----------------------------------

    st.subheader("📐 Image Dimensions")

    col1, col2, col3 = st.columns(3)

    col1.metric("Width", f"{width} pixels")
    col2.metric("Height", f"{height} pixels")
    col3.metric("Channels", channels)

    st.info(
        f"Total pixels: {width * height:,}"
    )

    # ----------------------------------
    # NUMPY ARRAY INFORMATION
    # ----------------------------------

    st.subheader("🔢 RGB Pixel Array")

    st.write("Shape of image array:", img_array.shape)

    st.write("Sample RGB pixel values:")

    st.code(str(img_array[0, 0].tolist()))

else:

    st.info(
        "No image uploaded yet. Please select an image to continue."
    )

# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption(
    "PixelLab | Digital Image Processing Simulator"
)
