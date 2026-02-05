# 🎓 AI 웹앱 개발 수업: AI-QR Master 만들기

## 1. 수업 개요 (Overview)
- **주제**: 파이썬(`Streamlit`)과 컴퓨터 비전(`OpenCV`)을 활용한 나만의 QR 리더 앱 만들기.
- **목표**:
    1.  웹캠과 이미지 처리에 대한 기초 이해.
    2.  사용자 경험(UX)을 고려한 앱 기능 개선 과정 학습.
    3.  실제 문제를 해결하는 알고리즘적 사고 배양 (예: 인식률 높이기).
- **난이도**: 초중급 (Python 기초 문법 필요)
- **소요 시간**: 약 2~3시간

---

## 2. 사전 준비 (Prerequisites)

### 필요 라이브러리
다음 명령어를 터미널에 입력하여 환경을 구성합니다.
```bash
pip install streamlit opencv-python-headless pyzbar numpy
```
- `streamlit`: 빠르게 웹 UI를 만드는 도구
- `opencv-python-headless`: 이미지 처리를 위한 강력한 라이브러리
- `pyzbar`: QR 코드 및 바고드를 해독하는 엔진

---

## 3. 단계별 실습 (Step-by-Step)

### Step 1: 헬로 월드 & 카메라 띄우기
가장 기본적인 화면을 구성합니다.

```python
import streamlit as st
from PIL import Image

st.title("📱 AI-QR Master")

# 카메라 입력 받기
img_file_buffer = st.camera_input("QR 코드를 찍어보세요")

if img_file_buffer is not None:
    img = Image.open(img_file_buffer)
    st.image(img, caption="촬영된 이미지")
```
> **학습 포인트**: `st.camera_input` 하나만으로 웹캠 기능을 구현할 수 있음을 확인합니다.

### Step 2: QR 코드 해독 로직 구현 (Core Logic)
`Process_image` 함수를 만들어 이미지를 분석합니다.

```python
import cv2
import numpy as np
from pyzbar.pyzbar import decode

def process_image(image_input):
    # 1. 이미지를 숫자 배열(Numpy array)로 변환
    img_array = np.array(image_input.convert('RGB'))
    
    # 2. 흑백 변환 (인식률 향상)
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    
    # 3. 디코딩
    decoded_objects = decode(gray)
    
    return decoded_objects

# (메인 코드에서 함수 호출하여 결과 출력)
```
> **학습 포인트**: 컴퓨터는 이미지를 숫자로 본다는 것과, 전처리(흑백 변환)가 왜 중요한지 설명합니다.

### Step 3: UI 확장 (탭 기능 & 이미지 업로드)
카메라가 없는 사용자를 위해 파일 업로드 기능을 추가합니다.

```python
tab1, tab2 = st.tabs(["📸 카메라", "📂 파일 업로드"])

with tab1:
    st.camera_input(...)

with tab2:
    uploaded_file = st.file_uploader("이미지 선택")
    if uploaded_file:
        # 업로드된 파일 처리 로직
```
> **학습 포인트**: 사용자 편의를 위해 인터페이스를 어떻게 구성해야 하는지 고민합니다.

### Step 4: 스마트 연결 기능 (Algorithm)
단순 텍스트 출력에서 나아가, URL인 경우 자동으로 버튼을 만들어줍니다.

```python
if qr_data.startswith(("http", "www")):
    st.link_button("🔗 연결하기", qr_data)
else:
    st.write(f"내용: {qr_data}")
```
> **학습 포인트**: 데이터의 형태(URL vs 텍스트)를 판단하고 그에 맞는 행동을 하도록 분기문(`if-else`)을 작성합니다.

---

## 4. 심화 문제 해결 (Problem Solving)

### ❓ 문제 발생: "기울어진 QR 코드가 인식이 안 돼요!"
**해결책 1: 명암 대비 조절 (Contrast)**
- 이미지를 더 선명하게 만드는 CLAHE 기법 적용.

**해결책 2: 다중 엔진 사용 (Fallback System)**
- `Pyzbar`가 실패하면 `OpenCV QRCodeDetector`가 한 번 더 시도하도록 로직 강화.

```python
# 예시: Pyzbar 실패 시 OpenCV 감지기 실행
if not results:
    qcd = cv2.QRCodeDetector()
    retval, decoded_info, ... = qcd.detectAndDecodeMulti(img_array)
```

---

## 5. 전체 코드 리뷰
완성된 `main.py` 파일의 구조를 훑어보며 전체 흐름을 정리합니다.
1. 라이브러리 임포트
2. 페이지 설정 (`set_page_config`)
3. 함수 정의 (`process_image`, `display_results`)
4. 메인 UI 및 탭 구성
5. 실행 및 테스트

---
*수업 자료 생성: 2026-02-05 By Team Anti-gravity*
