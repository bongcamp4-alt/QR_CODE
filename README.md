# 📱 AI-QR Master (Vision Reader)

> **환경**: Google Project IDX / Anti-gravity 기반 AI 협업 개발  
> **작성일**: 2026-02-05

사용자 장치의 카메라나 이미지 파일을 사용하여 QR 코드를 실시간으로 인식하고, 데이터를 처리하는 경량 웹 애플리케이션입니다.

## 🚀 주요 기능 (Features)
- **📸 실시간 카메라 스캔**: 웹캠을 통해 즉시 QR 코드를 읽습니다.
- **📂 이미지 업로드 지원**: 저장된 QR 코드 이미지(PNG, JPG 등)를 업로드하여 분석합니다.
- **🔗 스마트 연결**: URL을 자동으로 감지하여 '연결' 버튼을 생성합니다. (`www.` 시작 주소 포함)
- **🔍 구글 검색 연동**: URL이 아닌 텍스트 데이터는 구글 검색 버튼을 제공합니다.
- **⚡ 강력한 인식 엔진**: `Pyzbar`와 `OpenCV`를 이중으로 사용하여 기울어지거나 흐릿한 코드도 정확하게 인식합니다.
- **🛡️ 중복 방지**: 쿨다운(Cooldown) 타이머로 중복 스캔을 방지합니다.

## 🛠️ 설치 및 실행 (Installation & Usage)

### 1. 환경 설정
Python 3.10 이상이 필요합니다.
```bash
pip install -r requirements.txt
```
*`requirements.txt` 포함 라이브러리: `streamlit`, `opencv-python-headless`, `pyzbar`, `numpy`*

### 2. 앱 실행
```bash
streamlit run main.py
```
브라우저에서 `http://localhost:8501`로 접속하여 사용합니다.

---

## 📅 개발 과정 (Development Log)

이 프로젝트는 AI Assistant(Anti-gravity)와의 협업을 통해 단계적으로 발전했습니다.

### Phase 1: 핵심 기능 구현
- **목표**: Streamlit을 이용한 빠른 프로토타이핑.
- **구현**: `st.camera_input`을 사용하여 웹캠 입력을 받고, `pyzbar` 라이브러리로 QR 코드를 디코딩하는 기본 로직을 완성했습니다.

### Phase 2: 이미지 업로드 기능 확장
- **요청**: 카메라가 없는 환경이나 저장된 파일을 위한 지원 필요.
- **해결**: `st.tabs`를 도입하여 '카메라 모드'와 '업로드 모드'를 분리하고 UI 편의성을 높였습니다.

### Phase 3: UI/UX 최적화 및 연결성 강화
- **요청**: URL 스캔 시 바로 이동할 수 있는 직관적인 버튼 필요.
- **해결**:
    - 스캔된 데이터가 URL 형태일 경우 '연결' 버튼 강조.
    - 일반 텍스트일 경우 '구글 검색' 버튼으로 활용도 증대.
    - 상세 정보를 펼치지 않아도 버튼이 즉시 보이도록 배치 수정.

### Phase 4: 인식률 개선 (Robustness)
- **문제**: 기울어진 QR 코드나 특정 이미지에서 인식이 안 되는 현상 발생.
- **해결**:
    - 이미지 전처리(Grayscale + CLAHE 고대비 필터) 적용.
    - **OpenCV QRCodeDetector**를 예비(Fallback) 엔진으로 추가하여, `pyzbar`가 실패할 경우 2차 시도를 하도록 로직 강화.

---
*Created with ❤️ by User & AI Assistant*
