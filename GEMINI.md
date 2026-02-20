# 제미니 코드랩: BizTone Converter

이 문서는 BizTone Converter 프로젝트 작업을 위한 지침 컨텍스트를 제공합니다.

## 1. 프로젝트 개요

**BizTone Converter**는 사용자가 작성한 글을 전문적인 비즈니스 톤으로 바꾸는 데 도움을 주는 웹 기반 애플리케이션입니다. Python/Flask 백엔드는 Groq AI API를 활용하여 언어 변환을 수행하며, 간단한 HTML/CSS/JavaScript 프론트엔드를 특징으로 합니다.

### 주요 기술:
- **프론트엔드**: HTML, Tailwind CSS (CDN 방식), JavaScript
- **백엔드**: Python, Flask
- **AI 서비스**: Groq
- **실행 환경**: Python 가상 환경 (`.venv`)

### 프로젝트 구조:
- `frontend/`: 모든 정적 프론트엔드 파일(HTML, CSS, JS)을 포함합니다.
- `backend/`: Flask API 서버를 포함합니다.
  - `app.py`: API 요청 및 AI 통합을 처리하는 기본 애플리케이션 진입점입니다.
  - `requirements.txt`: 백엔드에 필요한 모든 Python 의존성 목록입니다.
- `PRD.md`: 프로젝트 목표와 명세를 상세히 기술한 제품 요구사항 문서입니다.
- `.env`: (생성 필요) 환경 변수, 특히 `GROQ_API_KEY`를 저장하기 위한 파일입니다.

---

## 2. 애플리케이션 빌드 및 실행 방법

이 프로젝트를 성공적으로 실행하려면 Python 환경을 설정하고, 의존성을 설치한 후, 백엔드 서버를 시작해야 합니다.

### 1단계: 환경 변수 설정

백엔드는 Groq 서비스의 API 키가 필요합니다.

1.  프로젝트의 루트 디렉터리(`C:\gemini-biztalk`)에 `.env`라는 이름의 파일을 생성합니다.
2.  다음과 같이 Groq API 키를 파일에 추가합니다:
    ```
    GROQ_API_KEY="your-api-key-here"
    ```
    `"your-api-key-here"` 부분을 실제 API 키로 교체하세요.

### 2단계: 가상 환경 활성화 및 의존성 설치

이 프로젝트는 의존성을 관리하기 위해 Python 가상 환경을 사용합니다. 이를 통해 다른 프로젝트와 충돌 없이 정확한 패키지 버전을 사용할 수 있습니다.

1.  **가상 환경 활성화:**
    터미널을 열고 다음 명령어를 실행하세요:
    ```powershell
    .venv\Scripts\activate
    ```
    이제 터미널 프롬프트에 `(.venv)` 접두사가 표시되어 가상 환경이 활성화되었음을 나타냅니다.

2.  **의존성 설치:**
    환경이 활성화되면 pip를 사용하여 필요한 Python 패키지를 설치합니다:
    ```powershell
    pip install -r backend/requirements.txt
    ```

### 3단계: 백엔드 서버 실행

환경을 활성화하고 의존성을 설치한 후, Flask 서버를 실행할 수 있습니다.

1.  **서버 시작:**
    ```powershell
    python backend/app.py
    ```
2.  서버가 `http://127.0.0.1:5000`에서 시작됩니다. 이제 웹 브라우저에서 이 주소로 이동하여 애플리케이션에 접속할 수 있습니다. `GROQ_API_KEY`가 설정되지 않은 경우 서버는 경고를 출력하지만 실행은 됩니다. 키가 제공될 때까지 API 호출은 실패합니다.

---

## 3. 개발 규칙

- **관심사 분리**: 프론트엔드와 백엔드는 서로 다른 디렉터리(`frontend/`, `backend/`)에서 관리하여 관심사를 분리합니다.
- **환경 관리**: 모든 Python 패키지는 전용 가상 환경 내에서 `pip`와 `requirements.txt`를 통해 관리됩니다.
- **API 키**: 모든 비밀 정보와 API 키는 `.env` 파일을 통해 관리되며, 소스 코드에 하드코딩해서는 안 됩니다.
