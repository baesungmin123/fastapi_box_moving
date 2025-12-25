# FastAPI Mesh Position Server

Three.js mesh의 위치를 관리하는 FastAPI 서버입니다.

## 기능

1. **GET `/api/mesh/initial-position`**: mesh의 최초 위치 정보를 반환
2. **GET `/api/mesh/position/stream`**: Server-Sent Events (SSE)로 mesh 위치를 실시간 스트리밍

## 요구사항

- Python 3.7 이상
- pip 19.0 이상 (권장: 최신 버전)

## 설치 방법

1. Python 가상 환경 생성 (선택사항)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

2. pip 업그레이드 (필요한 경우)
```bash
python -m pip install --upgrade pip
```

3. 의존성 설치
```bash
pip install -r requirements.txt
```

**참고:** Python 3.7 환경에서는 requirements.txt에 지정된 버전(fastapi==0.103.2, uvicorn==0.22.0)이 사용됩니다. Python 3.8 이상을 사용하는 경우 최신 버전을 사용할 수 있습니다.

## 실행 방법

```bash
python main.py
```

또는 uvicorn 직접 사용:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

서버가 실행되면 `http://localhost:8000`에서 접근 가능합니다.

## API 엔드포인트

### 1. GET `/api/mesh/initial-position`

mesh의 최초 위치 정보를 반환합니다.

**응답 예시:**
```json
{
  "position": {
    "x": -3,
    "y": 0,
    "z": 0
  },
  "left_bound": -3,
  "right_bound": 3
}
```

### 2. GET `/api/mesh/position/stream`

Server-Sent Events (SSE)로 mesh 위치를 실시간 스트리밍합니다.

**응답 형식:**
```
data: {"position": {"x": -2.99, "y": 0, "z": 0}, "direction": 1, "bounds": {"left": -3, "right": 3}}

data: {"position": {"x": -2.98, "y": 0, "z": 0}, "direction": 1, "bounds": {"left": -3, "right": 3}}
```

## 설정

`main.py` 파일에서 mesh 상태를 수정할 수 있습니다:

```python
mesh_state: Dict = {
    "position": {
        "x": -3,
        "y": 0,
        "z": 0
    },
    "direction": 1,  # 1: 오른쪽, -1: 왼쪽
    "left_bound": -3,
    "right_bound": 3,
    "speed": 0.01
}
```

## 프론트엔드 연동

프론트엔드(ex09.js)에서 다음과 같이 사용합니다:

1. 최초 위치 가져오기:
```javascript
const response = await fetch('http://localhost:8000/api/mesh/initial-position');
const data = await response.json();
```

2. SSE로 실시간 위치 수신:
```javascript
const eventSource = new EventSource('http://localhost:8000/api/mesh/position/stream');
eventSource.onmessage = (event) => {
    const data = JSON.parse(event.data);
    // mesh 위치 업데이트
};
```

## CORS 설정

현재는 모든 origin에서 접근 가능하도록 설정되어 있습니다. 프로덕션 환경에서는 특정 도메인으로 제한하는 것을 권장합니다.

```python
allow_origins=["http://localhost:8080"]  # 예시
```

