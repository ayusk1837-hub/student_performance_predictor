const form = document.getElementById("prediction-form");
const button = document.getElementById("submit-btn");
const emptyState = document.getElementById("empty-state");
const resultContent = document.getElementById("result-content");
const errorBox = document.getElementById("error");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.classList.add("hidden");
  button.disabled = true;
  button.innerHTML = "Analysing profile <span>···</span>";

  const payload = Object.fromEntries(new FormData(form).entries());
  for (const key in payload) payload[key] = Number(payload[key]);

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Prediction failed.");

    document.getElementById("score").textContent = result.score;
    document.getElementById("meter-fill").style.width = `${result.score}%`;
    const risk = document.getElementById("risk-label");
    risk.textContent = result.risk;
    risk.className = result.risk_key;
    const list = document.getElementById("suggestions");
    list.replaceChildren();
    result.suggestions.forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      list.appendChild(li);
    });
    document.getElementById("note").textContent = result.note;
    emptyState.classList.add("hidden");
    resultContent.classList.remove("hidden");
  } catch (error) {
    errorBox.textContent = error.message;
    errorBox.classList.remove("hidden");
  } finally {
    button.disabled = false;
    button.innerHTML = 'Predict performance <span>→</span>';
  }
});
