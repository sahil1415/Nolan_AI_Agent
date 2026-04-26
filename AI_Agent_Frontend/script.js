async function sendMessage() {

    const input = document.getElementById("userInput");
    const chatBox = document.getElementById("chatBox");

    const query = input.value.trim();

    if (!query) return;

    // User message
    const userDiv = document.createElement("div");

    userDiv.className = "message user-message";

    userDiv.innerHTML = query;

    chatBox.appendChild(userDiv);

    input.value = "";

    // Agent loading
    const agentDiv = document.createElement("div");

    agentDiv.className = "message agent-message";

    agentDiv.innerHTML = "Thinking...";

    chatBox.appendChild(agentDiv);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/recommend",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    query: query
                })
            }
        );

        const data = await response.json();

        let cleanResponse = data.response;

        // Clean formatting
        cleanResponse = cleanResponse.replace(/\*\*/g, "");
        cleanResponse = cleanResponse.replace(/\* /g, "• ");
        cleanResponse = cleanResponse.replace(/\n\n/g, "<br><br>");
        cleanResponse = cleanResponse.replace(/\n/g, "<br>");

        agentDiv.innerHTML = cleanResponse;

    } catch (error) {

        agentDiv.innerHTML = "Failed to connect to backend.";

        console.error(error);
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}


// ENTER TO SEND

document.getElementById("userInput").addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            sendMessage();
        }
    }
);