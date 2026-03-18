function sendMessage(message) {
    const messages = document.getElementById('chat-window');
    const userMessage = document.createElement('div');
    userMessage.innerHTML = message;
    userMessage.classList.add('chat-message', 'user-message');
    messages.appendChild(userMessage);

    const chatInput = document.getElementById('chat-input');
    chatInput.value = '';

    const chatSend = document.getElementById('chat-send');
    chatSend.disabled = true;

    fetch('/process_input', {
        method: 'POST',
        body: JSON.stringify({ input_text: message }),
        headers: {
            'Content-Type': 'application/json'
        }
    })
    .then(response => response.json())
    .then(data => {
        const chatbotMessage = document.createElement('div');
        chatbotMessage.innerHTML = data.relevant_info;
        chatbotMessage.classList.add('chat-message', 'chatbot-message');
        messages.appendChild(chatbotMessage);

        chatSend.disabled = false;
    })
    .catch(error => {
        console.error(error);
        chatSend.disabled = false;
    });
}

const chatForm = document.getElementById('chat-form');
chatForm.addEventListener('submit', event => {
    event.preventDefault();
    const chatInput = document.getElementById('chat-input');
    const message = chatInput.value;
    sendMessage(message);
});
