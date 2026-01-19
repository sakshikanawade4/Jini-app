// Voice recognition
const micBtn = document.getElementById('mic-btn');
let recognition;

if ('webkitSpeechRecognition' in window) {
    recognition = new webkitSpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = 'en-IN';
    
    recognition.onstart = function() {
        micBtn.classList.add('animate-pulse');
        micBtn.innerHTML = '🔴';
    };
    
    recognition.onresult = function(event) {
        const transcript = event.results[0][0].transcript;
        document.getElementById('user-input').value = transcript;
    };
    
    recognition.onend = function() {
        micBtn.classList.remove('animate-pulse');
        micBtn.innerHTML = '🎤';
    };
    
    micBtn.addEventListener('click', () => {
        recognition.start();
    });
} else {
    micBtn.disabled = true;
    micBtn.title = 'Voice not supported';
}