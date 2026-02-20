import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import groq

# .env 파일에서 환경 변수 로드
load_dotenv()

app = Flask(__name__)
# 개발 중 모든 오리진에 대해 CORS 허용
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Groq API 클라이언트 초기화 (Sprint 1에서는 직접 사용되지 않음)
# API 키는 환경 변수에서 가져옵니다.
# client = groq.Groq(
#     api_key=os.environ.get("GROQ_API_KEY"),
# )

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
    try:
        data = request.get_json()
        if not data or 'text' not in data or 'target' not in data:
            return jsonify({"error": "Invalid request. 'text' and 'target' are required."}), 400

        original_text = data.get('text')
        target = data.get('target')

        # Sprint 1 목표: 더미 응답 반환
        dummy_response = {
            "original_text": original_text,
            "converted_text": f"'{original_text}'에 대한 '{target}' 대상의 변환 결과 (더미 데이터)",
            "target": target
        }
        
        return jsonify(dummy_response), 200

    except Exception as e:
        # 간단한 에러 로깅
        print(f"An error occurred: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # Vercel 환경에서는 gunicorn과 같은 WSGI 서버를 사용하게 되므로,
    # 이 부분은 주로 로컬 개발 시에 사용됩니다.
    app.run(host='0.0.0.0', port=5001, debug=True)
