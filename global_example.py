# 예시 1: global 없이 수정 시도 (잘못된 예)
mesh_state = {"x": 10}

def wrong_modify():
    mesh_state = {"x": 20}  # ❌ 지역 변수로 인식
    print("함수 내부:", mesh_state)  # {"x": 20}

wrong_modify()
print("함수 외부:", mesh_state)  # {"x": 10} (변경되지 않음!)

print("-" * 50)

# 예시 2: global로 수정 (올바른 예)
mesh_state = {"x": 10}

def correct_modify():
    global mesh_state  # ✅ 전역 변수라고 명시
    mesh_state = {"x": 20}  # 전역 변수 수정
    print("함수 내부:", mesh_state)  # {"x": 20}

correct_modify()
print("함수 외부:", mesh_state)  # {"x": 20} (변경됨!)

print("-" * 50)

# 예시 3: 읽기는 global 불필요
mesh_state = {"x": 10}

def read_only():
    print("읽기:", mesh_state["x"])  # ✅ global 없이도 읽기 가능

read_only()

print("-" * 50)

# 예시 4: 딕셔너리 내부 값 수정 (주의!)
mesh_state = {"position": {"x": 10}}

def modify_dict_value():
    # 딕셔너리 내부 값을 수정할 때는 global이 필요할 수 있습니다
    # 하지만 일부 경우에는 작동할 수도 있습니다 (복잡함)
    mesh_state["position"]["x"] = 20  # ⚠️ 주의: 작동할 수도 있지만 권장하지 않음
    
def modify_dict_value_safe():
    global mesh_state  # ✅ 명시적으로 global 선언하는 것이 안전
    mesh_state["position"]["x"] = 30

modify_dict_value()
print("첫 번째 수정:", mesh_state)  # {"position": {"x": 20}}

modify_dict_value_safe()
print("두 번째 수정:", mesh_state)  # {"position": {"x": 30}}

