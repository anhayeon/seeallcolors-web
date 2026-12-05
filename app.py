import os
import tempfile

import streamlit as st
from PIL import Image
from seeallcolors import simulate_colorblindness
from seeallcolors.core import correct_colors, load_image
from seeallcolors.core import preserve_details
st.set_page_config(page_title="SeeAllColors Web Demo", layout="wide")

st.title("SeeAllColors: 색각 이상 시뮬레이션 및 보정 웹 데모")
st.write("이미지를 업로드하고 색각 이상 시뮬레이션 및 보정 결과를 확인해 보세요.")

with st.sidebar:
    st.header("시뮬레이션 설정")
    cb_label = st.selectbox(
        "색각 이상 유형 선택",
        options=["적색맹 (protanopia)", "녹색맹 (deuteranopia)", "청색맹 (tritanopia)"],
    )
    type_map = {
        "적색맹 (protanopia)": "protanopia",
        "녹색맹 (deuteranopia)": "deuteranopia",
        "청색맹 (tritanopia)": "tritanopia",
    }
    selected_type = type_map[cb_label]

uploaded_file = st.file_uploader(
    "이미지 파일을 업로드하세요 (JPG, PNG)",
    type=["png", "jpg", "jpeg"],
)


def load_uploaded_image(uploaded_file):
    """업로드된 파일을 임시 파일로 저장한 뒤 load_image로 읽어 (H, W, 3) uint8 배열로 돌려줍니다."""
    ext = os.path.splitext(uploaded_file.name)[1].lower()
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        tmp.write(uploaded_file.getbuffer())
        temp_path = tmp.name
    try:
        return load_image(temp_path)
    finally:
        os.remove(temp_path)


if uploaded_file is not None:
    try:
        original_img = load_uploaded_image(uploaded_file)
    except (FileNotFoundError, ValueError) as e:
        st.error(f"이미지를 불러오지 못했어요: {e}")
        st.stop()
    st.caption("load_image로 불러오기 완료")
    simulated_img = simulate_colorblindness(original_img, selected_type)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("원본 이미지")
        st.image(original_img, width="stretch")
    with col2:
        st.subheader(f"시뮬레이션 결과: {cb_label}")
        st.image(simulated_img, width="stretch")
else:
    st.info("위에서 이미지를 업로드하면 색각 이상 시뮬레이션 결과를 확인할 수 있습니다.")

if uploaded_file is not None and st.checkbox("색상 보정 적용 (correct_colors)", value=True):
    corrected_img = correct_colors(original_img, simulated_img, selected_type)
    st.subheader("색상 보정 결과")
    st.image(corrected_img, width="stretch")
    
    # 팀원 4: 원본 디테일 및 명암 합성
    if st.checkbox("디테일 보존 합성 (preserve_details)", value=True):
        final_img = preserve_details(original_img, corrected_img)
        st.subheader("디테일 보존 최종 결과")
        st.image(final_img, width="stretch")
