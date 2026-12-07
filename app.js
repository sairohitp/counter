const KEY = "tally-counter";
const value = document.querySelector("#value");
const step = document.querySelector("#step");
let count = Number(localStorage.getItem(KEY)) || 0;

function render() {
  value.textContent = count;
  value.className = "value" + (count > 0 ? " up" : count < 0 ? " down" : "");
  localStorage.setItem(KEY, count);
}

function apply(op) {
  const n = Math.max(1, Math.floor(Number(step.value)) || 1);
  if (op === "inc") count += n;
  if (op === "dec") count -= n;
  if (op === "reset") count = 0;
  render();
}

document.addEventListener("click", (e) => {
  const op = e.target.closest("[data-op]")?.dataset.op;
  if (op) apply(op);
});

document.addEventListener("keydown", (e) => {
  if (e.target === step) return;
  if (e.key === "+" || e.key === "=" || e.key === "ArrowUp") apply("inc");
  if (e.key === "-" || e.key === "ArrowDown") apply("dec");
  if (e.key === "0") apply("reset");
});

render();
