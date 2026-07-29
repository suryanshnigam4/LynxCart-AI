const input = document.querySelector("input");
const button = document.querySelector("button");
const messages = document.querySelector(".messages");

button.addEventListener("click", sendMessage);

input.addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

async function sendMessage() {

    const message = input.value.trim();

    if (message === "") return;

    messages.innerHTML += `
        <div style="text-align:right; margin:15px;">
            <div style="
                display:inline-block;
                background:#2563EB;
                color:white;
                padding:12px;
                border-radius:10px;
            ">
                ${message}
            </div>
        </div>
    `;

    input.value = "";

    try {

        const response = await fetch("/chat_api", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        messages.innerHTML += `
            <div class="bot-message">
                ${data.response}
            </div>
        `;

        messages.scrollTop = messages.scrollHeight;

    } catch (error) {

        console.error(error);

        messages.innerHTML += `
            <div class="bot-message">
                ❌ Server Error
            </div>
        `;
    }
}