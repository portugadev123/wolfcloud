const dialog = document.querySelector("#bot-dialog");
const newBotButton = document.querySelector("#new-bot-button");
const cancelButton = document.querySelector("#cancel-bot");
const botForm = document.querySelector("#bot-form");
const botName = document.querySelector("#bot-name");
const botError = document.querySelector("#bot-error");
const botList = document.querySelector("#bot-list");

function updateCounts() {
  const bots = [...document.querySelectorAll(".bot-row")];
  document.querySelector("#bot-count").textContent = bots.length;
  document.querySelector("#online-count").textContent =
    bots.filter((bot) => bot.querySelector(".status.running")).length;
  document.querySelector("#offline-count").textContent =
    bots.filter((bot) => bot.querySelector(".status:not(.running)")).length;
}

newBotButton?.addEventListener("click", () => dialog.showModal());
cancelButton?.addEventListener("click", () => dialog.close());

botForm?.addEventListener("submit", async (event) => {
  event.preventDefault();
  botError.textContent = "";
  const response = await fetch("/api/bots", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: botName.value }),
  });
  if (!response.ok) {
    const data = await response.json();
    botError.textContent = data.error || "Não foi possível criar o bot.";
    return;
  }
  window.location.reload();
});

botList?.addEventListener("click", async (event) => {
  const row = event.target.closest(".bot-row");
  if (!row) return;
  const botId = row.dataset.botId;

  if (event.target.classList.contains("toggle-button")) {
    const status = event.target.dataset.status;
    const response = await fetch(`/api/bots/${botId}/status`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status }),
    });
    if (response.ok) window.location.reload();
  }

  if (event.target.classList.contains("delete-button")) {
    if (!window.confirm("Excluir este bot?")) return;
    const response = await fetch(`/api/bots/${botId}`, { method: "DELETE" });
    if (response.ok) window.location.reload();
  }
});

updateCounts();
