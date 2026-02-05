import streamlit as st
import cv2
import numpy as np
from pyzbar.pyzbar import decode
from PIL import Image
import time

# --- Page Config ---
st.set_page_config(
    page_title="AI-QR Master",
    page_icon="📱",
    layout="centered"
)

# --- Header Section ---
st.title("📱 AI-QR Master")
st.markdown("""
**Vision Reader v1.0**
웹캠이나 모바일 카메라를 사용하여 QR 코드를 실시간으로 스캔하세요.
""")

# --- Sidebar for Options ---
with st.sidebar:
    st.header("설정 (Settings)")
    auto_contrast = st.checkbox("자동 대비 조정 (Auto Contrast)", value=True, help="어두운 환경에서 인식을 돕습니다.")
    cooldown = st.slider("스캔 쿨다운 (초)", 1, 5, 2, help="같은 QR 코드를 반복해서 스캔하는 것을 방지합니다.")

# --- Session State for Cooldown ---
if 'last_scan_time' not in st.session_state:
    st.session_state.last_scan_time = 0
if 'last_data' not in st.session_state:
    st.session_state.last_data = None

# --- Main Logic ---

def process_image(image_input):
    # Convert PIL Image to Numpy Array
    # Try multiple methods to detect QR code
    
    # Method 1: Pyzbar with Preprocessing
    img_array = np.array(image_input.convert('RGB'))
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    
    decoded_objects = decode(gray)
    if decoded_objects:
        return decoded_objects, img_array
        
    # Method 2: Pyzbar with CLAHE (High Contrast)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    gray_clahe = clahe.apply(gray)
    decoded_objects = decode(gray_clahe)
    if decoded_objects:
        return decoded_objects, img_array

    # Method 3: OpenCV QRCodeDetector (Better for rotation/skew sometimes)
    try:
        qcd = cv2.QRCodeDetector()
        retval, decoded_info, points, _ = qcd.detectAndDecodeMulti(img_array)
        if retval:
            # Wrap in object similar to pyzbar for compatibility
            class OpenCvQrObj:
                def __init__(self, data, type_):
                    self.data = data.encode('utf-8')
                    self.type = type_
            
            objs = []
            for data in decoded_info:
                if data:
                    objs.append(OpenCvQrObj(data, "QR_CODE (OpenCV)"))
            
            if objs:
                return objs, img_array
    except Exception:
        pass # OpenCV detection failed

    return [], img_array

def display_results(results, cooldown_check=True):
    if not results:
        st.warning("QR 코드가 감지되지 않았습니다. 이미지가 선명한지 확인해주세요.")
        return

    current_time = time.time()
    for obj in results:
        qr_data = obj.data.decode("utf-8")
        qr_type = obj.type
        
        # Check duplicate scan within cooldown (only for camera usually, but good for upload too logic-wise)
        if cooldown_check and (qr_data == st.session_state.last_data) and (current_time - st.session_state.last_scan_time < cooldown):
            st.info(f"방금 스캔된 코드입니다 ({cooldown}초 쿨다운 중)")
            continue
        
        # Update session
        if cooldown_check:
            st.session_state.last_scan_time = current_time
            st.session_state.last_data = qr_data
        
        # Display Result
        st.success("QR 코드 인식 성공!")
        
        # Smart URL Handling
        # Check if it looks like a URL (http, https, www, localhost, or ends with common TLD logic simplified)
        
        target_url = None
        is_url = False
        
        lower_data = qr_data.lower()
        
        if lower_data.startswith(("http://", "https://")):
            target_url = qr_data
            is_url = True
        elif lower_data.startswith("www."):
            target_url = "https://" + qr_data
            is_url = True
        elif "localhost" in lower_data:
             # Handle localhost:3000 etc.
             if not lower_data.startswith("http"):
                 target_url = "http://" + qr_data
             else:
                 target_url = qr_data
             is_url = True
        elif "." in lower_data and " " not in lower_data:
             # Simple heuristic for domain.com (no spaces, has dot) - careful not to catch regular sentences
             # But for QR codes, it's often a single URL.
             # Assume http if not specified
             target_url = "http://" + qr_data
             is_url = True
             
        if is_url and target_url:
             st.link_button("🔗 연결 (이동하기)", target_url, type="primary", use_container_width=True)
        else:
             # If not a direct URL, offer Google Search
             search_url = f"https://www.google.com/search?q={qr_data}"
             st.link_button("🔍 구글 검색 (Search)", search_url, use_container_width=True)
        
        # Details
        with st.expander(f"상세 정보 ({qr_type})", expanded=False):
            st.write(f"**Raw Data**: {qr_data}")
            st.code(qr_data)

# --- Tabs ---
tab1, tab2 = st.tabs(["📸 카메라 스캔 (Camera)", "📂 이미지 업로드 (Upload)"])

with tab1:
    st.markdown("### 실시간 인식")
    img_file_buffer = st.camera_input("카메라 버튼을 눌러 스캔하세요", help="카메라 권한 접근 허용이 필요합니다.")

    if img_file_buffer is not None:
        try:
            image = Image.open(img_file_buffer)
            results, _ = process_image(image)
            display_results(results, cooldown_check=True)
        except Exception as e:
            st.error(f"카메라 처리 중 오류: {e}")

with tab2:
    st.markdown("### 파일에서 인식")
    uploaded_file = st.file_uploader("QR 코드가 포함된 이미지를 선택하세요", type=['png', 'jpg', 'jpeg', 'bmp', 'webp'])
    
    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            st.image(image, caption="업로드된 이미지", use_container_width=True)
            results, _ = process_image(image)
            # Upload mode usually doesn't need cooldown logic strictly, but consistency is fine. 
            # Often users want to see result immediately even if same file, so maybe disable cooldown check for upload.
            display_results(results, cooldown_check=False) 
        except Exception as e:
            st.error(f"파일 처리 중 오류: {e}")

# --- Footer ---
st.markdown("---")
st.caption("© 2026 AI-QR Master | Powered by Google Project IDX & Anti-gravity")
