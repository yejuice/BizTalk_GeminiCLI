import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import groq

# .env 파일에서 환경 변수 로드
load_dotenv()

# Groq 클라이언트 초기화
api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    print("WARNING: GROQ_API_KEY environment variable not set. API calls will fail.")
    groq_client = None
else:
    groq_client = groq.Groq(api_key=api_key)

# 대상별 프롬프트 정의
PROMPTS = {
    "upward": """당신은 상사에게 보고하는 어조로 비즈니스 커뮤니케이션을 변환하는 전문 비서입니다. 다음 텍스트를 정중하고 격식 있는 보고 형식으로 변환하되, 핵심 내용을 명확하게 전달하고 불필요한 사족은 제거해 주세요.
    원문: {text}
    변환:""",
    "lateral": """당신은 동료와 협업하는 어조로 비즈니스 커뮤니케이션을 변환하는 전문 비서입니다. 다음 텍스트를 친절하고 상호 존중하는 어조로 변환하되, 요청 사항과 마감 기한을 명확히 전달하는 협조 요청 형식으로 작성해 주세요.
    원문: {text}
    변환:""",
    "external": """당신은 고객에게 응대하는 어조로 비즈니스 커뮤니케이션을 변환하는 전문 비서입니다. 다음 텍스트를 극존칭을 사용하고 전문성과 서비스 마인드를 강조하는 공식적인 고객 응대 형식으로 변환해 주세요. 안내, 공지, 사과 등의 목적에 부합하도록 작성해 주세요.
    원문: {text}
    변환:"""
}

# frontend 폴더를 정적 파일 및 템플릿 경로로 설정
app = Flask(__name__, 
            static_folder='../frontend', 
            static_url_path='')

# 개발 중 모든 오리진에 대해 CORS 허용
CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.route('/')
def index():
    """
    루트 경로 접속 시 frontend/index.html 파일을 반환합니다.
    """
    return app.send_static_file('index.html')

@app.route('/health', methods=['GET'])
def health_check():
    """
    서버 상태를 확인하기 위한 헬스 체크 엔드포인트
    """
    return jsonify({"status": "ok"}), 200

@app.route('/api/convert', methods=['POST'])
def convert_text():
    """
    텍스트 변환을 위한 API 엔드포인트.
    Sprint 1에서는 실제 변환 로직 대신 더미(dummy) 응답을 반환합니다.
    """
    if not groq_client:
        return jsonify({"error": "Server is missing GROQ_API_KEY configuration."}), 503

    try:
        data = request.get_json()
        if not data or 'text' not in data or 'target' not in data:
            return jsonify({"error": "Invalid request. 'text' and 'target' are required."}), 400

        original_text = data.get('text')
        target = data.get('target')

        if target not in PROMPTS:
            return jsonify({"error": "Invalid target specified."}), 400
        
        # Groq API 호출
        try:
            prompt_template = PROMPTS[target]
            
            chat_completion = groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt_template.format(text=original_text),
                    }
                ],
                model="moonshotai/kimi-k2-instruct-0905",
                temperature=0.7, # 창의적인 응답을 위해 0.7 설정
                max_tokens=1024, # 최대 200토큰으로 응답 제한
            )
            converted_text = chat_completion.choices[0].message.content

            response_data = {
                "original_text": original_text,
                "converted_text": converted_text,
                "target": target
            }
            
            return jsonify(response_data), 200

        except groq.APIConnectionError as e:
            print(f"Groq API Connection Error: {e}")
            return jsonify({"error": "Failed to connect to the AI service. Please check your network connection."}), 500
        except groq.RateLimitError as e:
            print(f"Groq API Rate Limit Error: {e}")
            return jsonify({"error": "AI service rate limit exceeded. Please try again after some time."}), 429
        except groq.APIStatusError as e:
            print(f"Groq API Status Error: {e}")
            return jsonify({"error": f"AI service returned an error: {e.status_code} - {e.response}"}), 500
        except Exception as e:
            print(f"An unexpected error occurred during AI processing: {e}")
            return jsonify({"error": "An unexpected error occurred during text conversion."}), 500

    except Exception as e:
        # 간단한 에러 로깅
        print(f"An error occurred: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # Vercel 환경에서는 gunicorn과 같은 WSGI 서버를 사용하게 되므로,
    # 이 부분은 주로 로컬 개발 시에 사용됩니다.
    app.run(host='0.0.0.0', port=5000, debug=True)
