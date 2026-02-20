# Gemini Codelab: BizTone Converter - 백엔드 (`backend/`)

이 문서는 BizTone Converter 프로젝트의 백엔드 (`backend/`) 디렉터리에 특화된 정보를 제공합니다.

## 1. 개요

`backend/` 디렉터리는 Groq AI API를 활용하여 텍스트 말투 변환 기능을 제공하는 Flask 기반의 RESTful API 서버를 포함합니다. 프론트엔드(`frontend/`)의 요청을 받아 텍스트를 처리하고 변환된 결과를 반환합니다.

## 2. 주요 파일

-   `app.py`: Flask 애플리케이션의 메인 엔트리 포인트입니다.
    -   환경 변수 (`.env`)를 로드하여 Groq API 키를 가져옵니다.
    -   Groq 클라이언트를 초기화하고 대상별 (상사, 동료, 고객) 프롬프트를 정의합니다.
    -   `index()` 함수를 통해 프론트엔드 (`frontend/index.html`) 파일을 제공합니다.
    -   `/health` 엔드포인트를 통해 서버 상태를 확인합니다.
    -   `/api/convert` 엔드포인트는 실제 텍스트 변환 로직을 담당하며, Groq AI API를 호출하여 입력된 텍스트와 대상에 따라 말투를 변환합니다.
    -   Groq API 통신 중 발생할 수 있는 다양한 오류 (연결, Rate Limit, API 상태 오류 등)를 처리합니다.
-   `requirements.txt`: 이 백엔드 서비스에 필요한 모든 Python 패키지 및 그 버전을 명시합니다.

## 3. 의존성 (Dependencies)

`backend/requirements.txt`에 정의된 주요 의존성은 다음과 같습니다:

-   `Flask`: 웹 애플리케이션 프레임워크
-   `python-dotenv`: `.env` 파일에서 환경 변수를 로드하기 위한 라이브러리
-   `Flask-Cors`: Flask 애플리케이션에서 CORS (Cross-Origin Resource Sharing)를 관리하기 위한 확장 기능
-   `groq`: Groq AI API와 통신하기 위한 Python 클라이언트 라이브러리

## 4. 백엔드 설정 및 실행 방법

백엔드 서버를 올바르게 실행하기 위한 단계는 다음과 같습니다. (루트 디렉터리의 `GEMINI.md`에서 전체 프로젝트 설정 가이드를 참조하세요.)

1.  **가상 환경 활성화**: 프로젝트 루트 디렉터리에서 다음 명령어를 사용하여 Python 가상 환경을 활성화합니다.
    ```powershell
    .venv\Scripts\activate
    ```
2.  **의존성 설치**: 가상 환경이 활성화된 상태에서 `backend/` 디렉터리에 필요한 Python 패키지를 설치합니다.
    ```powershell
    pip install -r backend/requirements.txt
    ```
3.  **환경 변수 설정**: Groq API 키가 `.env` 파일에 `GROQ_API_KEY="your-api-key-here"` 형식으로 설정되어 있는지 확인하세요. (프로젝트 루트에 `.env` 파일이 있어야 합니다.)
4.  **Flask 서버 실행**: `backend/` 디렉터리 (또는 프로젝트 루트 디렉터리에서 `python backend/app.py`로)에서 `app.py`를 실행하여 Flask 서버를 시작합니다.
    ```powershell
    python app.py
    ```
    서버는 기본적으로 `http://127.0.0.1:5000`에서 실행됩니다. `GROQ_API_KEY`가 설정되지 않은 경우 `/api/convert` 호출 시 `503 Service Unavailable` 오류가 발생할 수 있습니다.

## 5. API 엔드포인트

-   `GET /`: 프론트엔드의 `index.html` 파일을 반환합니다.
-   `GET /health`: 서버의 상태를 확인하는 헬스 체크 엔드포인트입니다. `{"status": "ok"}`를 반환합니다.
-   `POST /api/convert`: 텍스트 변환을 요청하는 메인 엔드포인트입니다.
    -   **요청 바디**: JSON 형식으로 `text` (원본 텍스트)와 `target` (변환 대상: `upward`, `lateral`, `external`)을 포함해야 합니다.
    -   **응답 바디**: 변환된 텍스트 (`converted_text`), 원본 텍스트 (`original_text`), 대상 (`target`)을 포함하는 JSON 객체를 반환합니다.
    -   **오류 처리**: API 키 누락, 잘못된 요청 형식, Groq API 통신 오류 등에 대한 적절한 HTTP 상태 코드와 오류 메시지를 반환합니다.

## 6. AI 통합

-   **AI 서비스**: Groq AI API
-   **사용 모델**: `moonshotai/kimi-k2-instruct-0905`
-   **프롬프트 엔지니어링**: `app.py` 내 `PROMPTS` 딕셔너리에 정의된 프롬프트를 사용하여, 요청된 `target` (상사, 동료, 고객)에 맞춰 AI가 적절한 톤앤매너로 텍스트를 변환하도록 지시합니다.