import streamlit as st
import random

st.title("🍕 점심 메뉴 추천기")
st.caption("음식을 입력하다가 '그만'을 입력하면 추천 목록이 완성됩니다.")

# 1. 세션 상태 초기화 (음식 목록 및 입력 종료 여부)
if "food_list" not in st.session_state:
    st.session_state.food_list = []
if "is_stopped" not in st.session_state:
    st.session_state.is_stopped = False  # '그만'을 쳤는지 기억하는 변수

# 2. '그만'을 치기 전까지만 입력창을 보여줌
if not st.session_state.is_stopped:
    with st.container(border=True):
        st.subheader("음식 이름을 입력하세요.")
        st.info("끝내려면 '그만'을 입력하고 엔터를 누르세요.")
        
        # 텍스트 입력창 (엔터를 치면 아래 로직이 실행됩니다)
        new_food = st.text_input("음식:", key="food_input").strip()
        
        if new_food:
            # 기존 조건문 로직 그대로 구현!
            if new_food == "그만":
                st.session_state.is_stopped = True
                st.rerun()  # 화면을 즉시 새로고침해서 입력창을 숨김
            else:
                if new_food not in st.session_state.food_list:
                    st.session_state.food_list.append(new_food)
                    st.toast(f"'{new_food}' 추가됨")
                    st.rerun()  # 입력창을 비우고 다음 입력을 받기 위해 새로고침



# 3. '그만'을 눌렀거나 후보가 있을 때 결과 보여주기
if st.session_state.food_list:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 후보 목록입니다.")
        # 기존 코드의 for item in food_list: print(item) 역할
        st.dataframe(st.session_state.food_list, column_config={"value": "음식명"}, use_container_width=True)

    with col2:
        # '그만'을 쳤을 때만 최종 메뉴를 추첨하여 출력
        if st.session_state.is_stopped:
            st.subheader("🎲 오늘의 메뉴는?")
            
            # 한 번만 뽑아서 저장하기 위해 세션 상태 사용
            if "result" not in st.session_state:
                st.session_state.result = random.choice(st.session_state.food_list)
                
            st.success(f"오늘의 추천 메뉴는 바로... **{st.session_state.result}**")
            st.balloons()
            
            # 다시 시작할 수 있는 버튼 제공
            if st.button("다시 하기 🔄", use_container_width=True):
                st.session_state.food_list = []
                st.session_state.is_stopped = False
                if "result" in st.session_state:
                    del st.session_state.result
                st.rerun()
        else:
            st.warning("⚠️ '그만'을 입력하시면 메뉴 추첨이 시작됩니다.")
else:
    st.write("음식을 입력해 주세요.")