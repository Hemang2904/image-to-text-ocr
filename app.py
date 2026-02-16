import streamlit as st
from PIL import Image
import pytesseract

# --- Configuration ---
st.set_page_config(page_title="Image to Text OCR", page_icon="📝", layout="centered")

st.title("📝 Image to Text Converter")
st.markdown("Upload an image to extract text using Tesseract OCR.")

# --- Sidebar ---
with st.sidebar:
    st.info("This app runs entirely on Streamlit Cloud using Tesseract.")
    st.markdown("---")
    st.write("Supported Formats: PNG, JPG, JPEG, TIFF")

# --- Main Logic ---
uploaded_file = st.file_uploader("Upload Image", type=['png', 'jpg', 'jpeg', 'tiff', 'bmp'])

if uploaded_file is not None:
    # 1. Load Image
    image = Image.open(uploaded_file)
    
    st.image(image, caption="Uploaded Image", use_container_width=True)
    
    if st.button("Extract Text", type="primary"):
        with st.spinner("Processing..."):
            try:
                # 2. Extract Text
                # Default is English. You can add lang='eng+hin' if languages are installed.
                text = pytesseract.image_to_string(image)
                
                # 3. Display Result
                if text.strip():
                    st.success("Extraction Complete!")
                    st.text_area("Extracted Text", text, height=300)
                    
                    # 4. Download Button
                    st.download_button(
                        label="Download Text as .txt",
                        data=text,
                        file_name="extracted_text.txt",
                        mime="text/plain"
                    )
                else:
                    st.warning("No text found in the image.")
                    
            except Exception as e:
                st.error(f"Error during OCR: {e}")
                st.error("If running locally, make sure Tesseract is installed and in your PATH.")
