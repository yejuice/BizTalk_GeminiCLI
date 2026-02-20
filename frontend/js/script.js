/* frontend/js/script.js */
// Sprint 2에서 백엔드 API 연동 로직이 구현될 예정입니다.

console.log("BizTone Converter Sprint 1: JavaScript 파일 로드 완료");

document.addEventListener('DOMContentLoaded', () => {
    const convertBtn = document.getElementById('convert-btn');
    
    if(convertBtn) {
        convertBtn.addEventListener('click', () => {
            const originalText = document.getElementById('original-text').value;
            const target = document.getElementById('target-select').value;

            console.log("변환 요청:", { originalText, target });
            
            // Sprint 2에서 실제 API 호출 코드를 여기에 추가합니다.
            // 예: fetch('http://127.0.0.1:5001/api/convert', ...)

            const convertedTextArea = document.getElementById('converted-text');
            convertedTextArea.innerText = "Sprint 2에서 실제 변환 결과가 여기에 표시됩니다.";
        });
    }
});
