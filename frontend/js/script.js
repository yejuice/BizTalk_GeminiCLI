/* frontend/js/script.js */

document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const originalText = document.getElementById('original-text');
    const targetSelect = document.getElementById('target-select');
    const convertBtn = document.getElementById('convert-btn');
    const btnText = convertBtn.querySelector('.btn-text');
    const btnIcon = convertBtn.querySelector('.btn-icon');
    const spinner = convertBtn.querySelector('.spinner');
    
    const currentCharCount = document.getElementById('current-chars');
    const convertedTextContainer = document.getElementById('converted-text-container');
    const copyBtn = document.getElementById('copy-btn');
    const feedbackSection = document.getElementById('feedback-section');
    const errorMessage = document.getElementById('error-message');
    const retryBtn = document.getElementById('retry-btn');
    const toast = document.getElementById('toast');

    // API Configuration
    const API_ENDPOINT = '/api/convert'; // Relative path for Vercel/Deployment

    // 1. Character Counter
    originalText.addEventListener('input', () => {
        const length = originalText.value.length;
        currentCharCount.textContent = length;
        
        // Visual warning if near limit
        if (length >= 450) {
            currentCharCount.style.color = '#D0021B';
        } else {
            currentCharCount.style.color = '#888';
        }
    });

    // 2. Conversion Logic
    async function convertText() {
        const text = originalText.value.trim();
        const target = targetSelect.value;

        if (!text) {
            alert('변환할 내용을 입력해 주세요.');
            return;
        }

        // Set Loading State
        setLoading(true);
        hideError();

        try {
            const response = await fetch(API_ENDPOINT, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    text: text,
                    target: target
                }),
            });

            if (!response.ok) {
                throw new Error('API request failed');
            }

            const data = await response.json();
            
            // Display Result
            displayResult(data.converted_text);
        } catch (error) {
            console.error('Conversion Error:', error);
            showError();
        } finally {
            setLoading(false);
        }
    }

    // 3. UI Helpers
    function setLoading(isLoading) {
        if (isLoading) {
            convertBtn.disabled = true;
            btnText.classList.add('hidden');
            btnIcon.classList.add('hidden');
            spinner.classList.remove('hidden');
            convertedTextContainer.textContent = 'AI가 말투를 정중하게 다듬고 있습니다...';
        } else {
            convertBtn.disabled = false;
            btnText.classList.remove('hidden');
            btnIcon.classList.remove('hidden');
            spinner.classList.add('hidden');
        }
    }

    function displayResult(result) {
        convertedTextContainer.classList.remove('flex', 'justify-center', 'items-center', 'text-center', 'text-custom-gray');
        convertedTextContainer.textContent = result;
        feedbackSection.classList.remove('hidden');
    }

    function showError() {
        convertedTextContainer.classList.add('hidden');
        feedbackSection.classList.add('hidden');
        errorMessage.classList.remove('hidden');
    }

    function hideError() {
        convertedTextContainer.classList.remove('hidden');
        errorMessage.classList.add('hidden');
    }

    // 4. Copy to Clipboard
    copyBtn.addEventListener('click', async () => {
        const textToCopy = convertedTextContainer.textContent;
        
        if (!textToCopy || convertedTextContainer.classList.contains('placeholder-text')) {
            return;
        }

        try {
            await navigator.clipboard.writeText(textToCopy);
            showToast('복사되었습니다!');
        } catch (err) {
            console.error('Copy failed:', err);
            // Fallback for older browsers
            const textArea = document.createElement("textarea");
            textArea.value = textToCopy;
            document.body.appendChild(textArea);
            textArea.select();
            document.execCommand("copy");
            document.body.removeChild(textArea);
            showToast('복사되었습니다!');
        }
    });

    function showToast(message) {
        toast.textContent = message;
        toast.classList.remove('hidden');
        toast.style.opacity = '1';
        
        setTimeout(() => {
            toast.style.opacity = '0';
            setTimeout(() => {
                toast.classList.add('hidden');
            }, 300);
        }, 2000);
    }

    // 5. Feedback Logic
    const feedbackBtns = document.querySelectorAll('.btn-feedback');
    feedbackBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const feedbackType = btn.getAttribute('data-feedback');
            console.log('User Feedback:', feedbackType);
            
            // UI Feedback
            feedbackBtns.forEach(b => b.classList.remove('active'));
            btn.style.backgroundColor = feedbackType === 'helpful' ? '#e6fffb' : '#fff1f0';
            btn.style.borderColor = feedbackType === 'helpful' ? '#50E3C2' : '#D0021B';
            
            showToast('피드백이 전달되었습니다. 감사합니다!');
            
            // Sprint 3/4에서 피드백 수집 API 연동 가능
        });
    });

    // Event Listeners
    convertBtn.addEventListener('click', convertText);
    retryBtn.addEventListener('click', convertText);

    // Initial State
    console.log('BizTone Converter UI Ready.');
});
