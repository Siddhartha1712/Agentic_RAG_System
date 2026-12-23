
// API Base URL
const API_BASE = "/api";

// HTML Elements
const chatBox = document.getElementById("chat-box");
const chatForm = document.getElementById("chat-form");
const questionInput = document.getElementById("question");
const sendBtn = document.getElementById("send-btn");
const welcome = document.getElementById("welcome");
const newChatBtn = document.getElementById("new-chat");

const uploadForm = document.getElementById("upload-form");
const uploadBtn = document.getElementById("upload-btn");
const uploadStatus = document.getElementById("upload-status");

let chatBusy = false;


// ================================
// HANDLE API RESPONSE
// ================================

async function handleResponse(response) {

    const data = await response.json();

    if (!response.ok) {

        let message = data.detail || "Something went wrong";

        if (Array.isArray(message)) {
            message = message.map(item => item.msg).join(", ");
        }

        throw new Error(message);
    }

    return data;
}


// ================================
// CHECK SERVER HEALTH
// ================================

async function checkHealth() {

    const status = document.getElementById("health-status");
    const dot = document.getElementById("status-dot");

    try {

        const response = await fetch(`${API_BASE}/health`);

        const data = await handleResponse(response);

        if (data.status !== "ok") {
            throw new Error("Server unavailable");
        }

        status.textContent = "Server Online";
        dot.className = "online";

    } catch (error) {

        status.textContent = "Server Offline";
        dot.className = "offline";

    }
}


// ================================
// SCROLL TO BOTTOM
// ================================

function scrollToBottom() {

    chatBox.scrollTop = chatBox.scrollHeight;

}


// ================================
// ADD CHAT MESSAGE
// ================================

function addMessage(content, role) {

    welcome.hidden = true;

    const message = document.createElement("div");

    message.classList.add("message", role);

    const label = document.createElement("div");

    label.className = "message-label";

    label.textContent = role === "user"
        ? "You"
        : "Agentic RAG";

    const messageContent = document.createElement("div");

    messageContent.className = "message-content";

    // Safe rendering of LLM-generated text
    messageContent.textContent = content;

    message.appendChild(label);
    message.appendChild(messageContent);

    chatBox.appendChild(message);

    scrollToBottom();

    return message;
}


// ================================
// DISPLAY SOURCE
// ================================

function addSource(message, source) {

    if (!source) return;

    const badge = document.createElement("span");

    badge.className = "source-badge";

    badge.textContent = `Source: ${source}`;

    message.appendChild(badge);
}


// ================================
// DISPLAY CITATIONS AND TRACE
// ================================

function addDetails(message, title, items) {

    if (!Array.isArray(items) || items.length === 0) return;

    const details = document.createElement("details");

    details.className = "response-details";

    const summary = document.createElement("summary");

    summary.textContent = `${title} (${items.length})`;

    details.appendChild(summary);

    const list = document.createElement("ul");

    items.forEach(item => {

        const li = document.createElement("li");

        if (typeof item === "object") {

            li.textContent = JSON.stringify(item, null, 2);

        } else {

            li.textContent = item;

        }

        list.appendChild(li);

    });

    details.appendChild(list);

    message.appendChild(details);
}


// ================================
// DISPLAY REWRITTEN QUERY
// ================================

function addRewrittenQuery(message, original, rewritten) {

    if (!rewritten || original === rewritten) return;

    const details = document.createElement("details");

    details.className = "response-details";

    const summary = document.createElement("summary");

    summary.textContent = "Rewritten Query";

    const content = document.createElement("p");

    content.textContent = rewritten;

    details.appendChild(summary);
    details.appendChild(content);

    message.appendChild(details);
}


// ================================
// SEND QUESTION TO RAG AGENT
// ================================

async function sendQuestion(question) {

    const response = await fetch(`${API_BASE}/chat`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            question: question
        })

    });

    return await handleResponse(response);
}


// ================================
// HANDLE CHAT FORM
// ================================

chatForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    if (chatBusy) return;

    const question = questionInput.value.trim();

    if (question.length < 2 || question.length > 3000) {
        return;
    }

    chatBusy = true;

    addMessage(question, "user");

    questionInput.value = "";

    sendBtn.disabled = true;
    newChatBtn.disabled = true;

    sendBtn.textContent = "Processing...";

    const loadingMessage = addMessage(
        "Thinking and retrieving information...",
        "assistant"
    );

    loadingMessage.setAttribute("aria-busy", "true");

    try {

        const result = await sendQuestion(question);

        const content = loadingMessage.querySelector(
            ".message-content"
        );

        content.textContent =
            result.answer || "No answer received.";

        // Display source used
        addSource(
            loadingMessage,
            result.source_used
        );

        // Display citations
        addDetails(
            loadingMessage,
            "Citations",
            result.citations
        );

        // Display agent execution trace
        addDetails(
            loadingMessage,
            "Execution Trace",
            result.trace
        );

        // Display rewritten query
        addRewrittenQuery(
            loadingMessage,
            question,
            result.rewritten_query
        );

    } catch (error) {

        loadingMessage.classList.add("error");

        loadingMessage.querySelector(
            ".message-content"
        ).textContent = `Error: ${error.message}`;

    } finally {

        chatBusy = false;

        loadingMessage.removeAttribute("aria-busy");

        sendBtn.disabled = false;
        newChatBtn.disabled = false;

        sendBtn.textContent = "Send ↑";

        questionInput.focus();

        scrollToBottom();

    }

});


// ================================
// ENTER TO SEND MESSAGE
// ================================

questionInput.addEventListener("keydown", function(event) {

    if (
        event.key === "Enter" &&
        !event.shiftKey &&
        !event.isComposing
    ) {

        event.preventDefault();

        if (!chatBusy) {
            chatForm.requestSubmit();
        }
    }

});


// ================================
// SUGGESTED QUESTIONS
// ================================

document.querySelectorAll(".suggestion").forEach(button => {

    button.addEventListener("click", function() {

        questionInput.value = this.dataset.question;

        questionInput.focus();

    });

});


// ================================
// NEW CONVERSATION
// ================================

newChatBtn.addEventListener("click", function() {

    if (chatBusy) return;

    document.querySelectorAll(".message").forEach(message => {
        message.remove();
    });

    welcome.hidden = false;

    questionInput.value = "";

    questionInput.focus();

});


// ================================
// UPLOAD AND INDEX DOCUMENT
// ================================

uploadForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const documentInput = document.getElementById("document");

    const adminKeyInput = document.getElementById("admin-key");

    const file = documentInput.files[0];

    const adminKey = adminKeyInput.value;

    if (!file) {

        uploadStatus.textContent = "Please select a document.";

        uploadStatus.className = "error";

        return;
    }

    if (!adminKey) {

        uploadStatus.textContent = "Please enter the admin key.";

        uploadStatus.className = "error";

        return;
    }

    // Create multipart form data
    const formData = new FormData();

    formData.append("file", file);

    uploadBtn.disabled = true;

    uploadBtn.textContent = "Indexing...";

    uploadStatus.className = "";

    uploadStatus.textContent =
        "Uploading and indexing your document...";

    try {

        const response = await fetch(`${API_BASE}/ingest`, {

            method: "POST",

            headers: {
                "x-admin-key": adminKey
            },

            body: formData

        });

        const result = await handleResponse(response);

        uploadStatus.className = "success";

        uploadStatus.textContent =
            `${result.file} indexed successfully. ` +
            `${result.chunks} chunks created.`;

        uploadForm.reset();

    } catch (error) {

        uploadStatus.className = "error";

        uploadStatus.textContent = `Error: ${error.message}`;

    } finally {

        adminKeyInput.value = "";

        uploadBtn.disabled = false;

        uploadBtn.textContent = "Upload & Index";

    }

});


// ================================
// INITIALIZE APPLICATION
// ================================

checkHealth();

// Check server status every 30 seconds
setInterval(checkHealth, 30000);
