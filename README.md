# SeeAllColors Web Demo

`seeallcolors` 라이브러리를 불러와 색각 이상 시뮬레이션 및 보정 결과를 확인하는 Streamlit 웹 애플리케이션입니다.

## 설치 및 실행

1. 저장소를 클론하고 폴더로 이동합니다.
   ```bash
   git clone https://github.com/anhayeon/seeallcolors-web.git
   cd seeallcolors-web
   ```
2. 가상환경을 만들고 활성화합니다.
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```
3. 필요한 패키지를 설치합니다. (`seeallcolors` 라이브러리는 GitHub 최신 코드로 설치됩니다)
   ```bash
   pip install -r requirements.txt
   ```
4. 앱을 실행합니다.
   ```bash
   streamlit run app.py
   ```

## 사용 방법

1. 브라우저(http://localhost:8501)에서 왼쪽 사이드바의 **색각 이상 유형**을 선택합니다.
2. JPG/PNG 이미지를 업로드하면 원본, 시뮬레이션, 색상 보정, 디테일 보존 결과가 순서대로 표시됩니다.
3. **결과 이미지 저장** 버튼을 누르면 최종 결과가 `result_image.png`로 저장되고, **결과 이미지 다운로드** 버튼으로 받을 수 있습니다.