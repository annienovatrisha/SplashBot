const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

// Bubbles animation
function createBubble() {
    const bubble = document.createElement("div");
    bubble.classList.add("bubble");
    bubble.style.left = Math.random() * 100 + "vw";
    bubble.style.width = bubble.style.height = Math.random() * 20 + 10 + "px";
    document.querySelector(".bubble-container").appendChild(bubble);
    setTimeout(() => bubble.remove(), 7000);
}
setInterval(createBubble, 500);

// Send message
function sendMessage() {
    const msg = userInput.value.trim();
    if (!msg) return;

    appendMessage(msg, "user");
    userInput.value = "";

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
    .then(res => res.json())
    .then(data => appendMessage(data.reply, "bot"))
    .catch(err => appendMessage("🤔 Something went wrong!", "bot"));
}

function appendMessage(msg, sender) {
    const div = document.createElement("div");
    div.classList.add("message", sender);
    div.innerHTML = msg.replace(/\n/g, "<br>");
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") sendMessage();
});
