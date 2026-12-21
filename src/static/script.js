async function loadInfo() {
    const response = await fetch("/api/info");
    const data = await response.json();

    document.getElementById("version").textContent = data.version;
    document.getElementById("environment").textContent = data.environment;
    document.getElementById("pod").textContent = data.pod;
    document.getElementById("node").textContent = data.node;
    document.getElementById("uptime").textContent = data.uptime + " сек.";

    document.getElementById("status").textContent =
    "Запрос выполнен: " + new Date().toLocaleTimeString();
}

document.getElementById("refresh").addEventListener("click", loadInfo);

loadInfo();