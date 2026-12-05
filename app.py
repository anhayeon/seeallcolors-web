import os
import tempfile

import streamlit as st
from PIL import Image
from seeallcolors import simulate_colorblindness
from seeallcolors.core import correct_colors, load_image, save_corrected_image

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


if uploaded_file is not None:
    st.subheader("결과 저장")
    if "final_img" not in globals():
        st.warning("최종 결과를 저장하려면 '색상 보정'과 '디테일 보존 합성'을 모두 켜 주세요.")
    elif st.button("결과 이미지 저장 (save_corrected_image)"):
        out_path = "result_image.png"
        if save_corrected_image(final_img, out_path):
            st.success(f"저장 완료: {out_path}")
            with open(out_path, "rb") as f:
                st.download_button(
                    label="결과 이미지 다운로드 (PNG)",
                    data=f.read(),
                    file_name=out_path,
                    mime="image/png",
                )
