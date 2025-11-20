import streamlit as st
from PIL import Image, ImageOps
import io

# --- Page Configuration ---
st.set_page_config(page_title="Visual Director AI", layout="centered")

# --- CSS for "Professional/Glassmorphism" Look ---
st.markdown("""
<style>
    .stApp {
        background: rgb(14, 17, 23);
    }
    .main-header {
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
        color: #FAFAFA;
        text-align: center;
        padding-bottom: 20px;
    }
    .sub-text {
        text-align: center;
        color: #A0A0A0;
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

# --- HELPER FUNCTION: Memory Protection ---
def resize_image_for_web(image, max_width=1920):
    """
    Resizes high-res images to prevent 'Out of Memory' crashes 
    on the Free Tier (which limits RAM to ~1GB).
    """
    width, height = image.size
    if width > max_width:
        # Calculate new height to maintain aspect ratio
        ratio = max_width / width
        new_height = int(height * ratio)
        # Use LANCZOS filter for high-quality downscaling
        return image.resize((max_width, new_height), Image.Resampling.LANCZOS)
    return image

# --- UI Layout ---
st.markdown("<h1 class='main-header'>Image Processing Interface</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-text'>Upload an image to Upscale (Resolution) or Update (Generative Edit)</p>", unsafe_allow_html=True)

# File Uploader
uploaded_file = st.file_uploader("", type=['png', 'jpg', 'jpeg'])

if uploaded_file is not None:
    try:
        # Open image
        original_image = Image.open(uploaded_file)
        
        # Apply Memory Protection (Resize if huge)
        image = resize_image_for_web(original_image)
        
        # Display the (potentially resized) image
        st.image(image, caption="Source Image (Web Optimized)", use_column_width=True)
        
        st.divider()
        
        # Two Columns for Options
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("✨ 1. Upscale Image", use_container_width=True):
                with st.spinner('Simulating Upscale Process...'):
                    st.success("Image processed! (This is a UI Mockup)")

        with col2:
            if st.button("🎨 2. Update / Modify", use_container_width=True):
                st.session_state.show_edit_input = True

        # Conditional Input for Option 2
        if st.session_state.get('show_edit_input'):
            st.markdown("### Generative Edit Instructions")
            user_prompt = st.text_input("Describe your changes...")
            
            if st.button("Generate Updates"):
                if user_prompt:
                    with st.spinner(f'Processing: "{user_prompt}"...'):
                        st.success("Request sent! (This is a UI Mockup)")
                else:
                    st.warning("Please enter a prompt.")
                    
    except Exception as e:
        st.error(f"Error processing image: {e}")