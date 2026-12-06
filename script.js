const form = document.getElementById("emi-form");
const errorBox = document.getElementById("error");
const results = document.getElementById("results");
const scheduleBody = document.getElementById("schedule-body");
let latestSchedule = [];

const money = value => new Intl.NumberFormat("en-IN", {
  style: "currency", currency: "INR", maximumFractionDigits: 2
}).format(value);

form.addEventListener("submit", async event => {
  event.preventDefault();
  errorBox.textContent = "";
  const payload = {
    principal: document.getElementById("principal").value,
    rate: document.getElementById("rate").value,
    tenure: document.getElementById("tenure").value,
    unit: document.getElementById("unit").value
  };

  try {
    const response = await fetch("/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Calculation failed.");

    document.getElementById("emi").textContent = money(data.emi);
    document.getElementById("principal-out").textContent = money(data.principal);
    document.getElementById("interest-out").textContent = money(data.total_interest);
    document.getElementById("total-out").textContent = money(data.total_payment);

    latestSchedule = data.schedule;
    scheduleBody.innerHTML = "";
    data.schedule.forEach(row => {
      const tr = document.createElement("tr");
      [row.month, money(row.payment), money(row.principal),
       money(row.interest), money(row.balance)].forEach(value => {
        const td = document.createElement("td");
        td.textContent = value;
        tr.appendChild(td);
      });
      scheduleBody.appendChild(tr);
    });
    results.classList.remove("hidden");
  } catch (error) {
    results.classList.add("hidden");
    errorBox.textContent = error.message;
  }
});

document.getElementById("download-btn").addEventListener("click", () => {
  if (!latestSchedule.length) return;
  const headings = ["Month", "EMI", "Principal", "Interest", "Outstanding Balance"];
  const rows = latestSchedule.map(r => [r.month, r.payment, r.principal, r.interest, r.balance]);
  const csv = [headings, ...rows].map(row => row.join(",")).join("\n");
  const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "loan-amortization-schedule.csv";
  link.click();
  URL.revokeObjectURL(url);
});
