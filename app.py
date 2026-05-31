import streamlit as st

# 사이드바 메뉴
page = st.sidebar.selectbox(
    "페이지 선택",
    ["난수 생성기", "설명"]
)

# =========================
# 난수 생성기 페이지
# =========================
if page == "난수 생성기":

    st.title("LCG 의사난수 생성기")

    seed = st.number_input("시드(seed)", value=1)
    a = st.number_input("a", value=7)
    b = st.number_input("b", value=11)
    m = st.number_input("m", value=100)

    if st.button("난수 생성"):
        x = (a * seed + b) % m
        st.success(f"생성된 난수: {x}")

# =========================
# 설명 페이지
# =========================
elif page == "설명":

    st.title("라바램프와 암호화")

    st.header("난수란?")

    st.write("""
    난수(Random Number)는 예측할 수 없는 숫자를 의미한다.
    암호화에서는 난수를 이용해 암호화 키를 생성하고
    데이터를 안전하게 보호한다.
    """)

    st.header("LCG 의사난수 생성기")

    st.write("""
    이 웹사이트는 선형 합동 생성기(LCG)를 이용하여
    의사난수를 생성한다.

    x(n+1) = (a·x(n) + b) mod m

    의 식을 반복 계산하여 난수열을 만든다.
    """)

    st.header("Cloudflare의 라바램프")

    st.write("""
    Cloudflare는 실제 라바램프의 움직임을 카메라로 촬영하여
    예측 불가능한 물리적 정보를 얻는다.

    이렇게 얻은 정보는 암호화에 사용되는 진정한 난수 생성에
    활용될 수 있다.
    """)

    st.header("LCG 의사난수 생성기를 사용할 때의 한계점")

    st.write("""
   LCG 의사난수 생성기에서 난수를 생성하게 되면 어느정도 예측가능한 
   암호화가 진행되기 때문에 실제 사례에서는 이보다 더욱 복잡한 방법들
   을 사용한다. 그러나 이번 체험에서는 LCG 의사난수 생성기를 사용하여
   난수를 생성하여 사용하는 과정을 이해하는 것을 목표로 해보았다.
    """)