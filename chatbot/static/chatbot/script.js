function sendMessage() {
    let userMessage = document.getElementById("userMessage").value;
    if (userMessage.trim() === "") return;

    // Display user message
    let chatbox = document.getElementById("chatbox");
    let userBubble = `<div class='message user-message'>${userMessage}</div>`;
    chatbox.innerHTML += userBubble;

    // Clear input
    document.getElementById("userMessage").value = "";

    // Send to backend for mood analysis (Django endpoint)
    fetch("/analyze_mood/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCSRFToken(),
        },
        body: JSON.stringify({ message: userMessage }),
    })
    .then(response => response.json())
    .then(data => {
        // Display bot response based on mood
        let botBubble = `<div class='message bot-message'>${data.response}</div>`;
        chatbox.innerHTML += botBubble;
        chatbox.scrollTop = chatbox.scrollHeight;
    });
}

function getCSRFToken() {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
        const cookies = document.cookie.split(";");
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.startsWith("csrftoken=")) {
                cookieValue = decodeURIComponent(cookie.substring("csrftoken=".length));
                break;
            }
        }
    }
    return cookieValue;
}
