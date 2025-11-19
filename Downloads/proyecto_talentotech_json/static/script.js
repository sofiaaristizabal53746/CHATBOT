function addMessage(t, s) {
    const box = document.getElementById("chat-box");
    let d = document.createElement("div");
    d.className = (s === "user" ? "text-right" : "text-left") + " my-2";
    d.innerHTML = `<span class="px-3 py-2 rounded ${s === "user" ? "bg-blue-600 text-white" : "bg-gray-300"}">${t}</span>`;
    box.appendChild(d); box.scrollTop = box.scrollHeight;
}
async function sendMessage() {
    const inp = document.getElementById("user-input");
    const msg = inp.value.trim(); if (!msg) return;
    addMessage(msg, "user"); inp.value = "";
    const r = await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message: msg }) });
    const data = await r.json(); addMessage(data.response, "bot");
}