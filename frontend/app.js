const form = document.getElementById("prediction-form");
const locationSelect = document.getElementById("location");
const button = document.getElementById("submit-btn");
const errorBox = document.getElementById("form-error");

async function getJSON(url, options = {}) {
  const response = await fetch(url, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || `Request failed (${response.status})`);
  return data;
}

async function initialize() {
  try {
    const [health, data] = await Promise.all([
      getJSON("/api/health/ready"),
      getJSON("/api/locations")
    ]);
    document.getElementById("status-text").textContent = `Model online · ${health.feature_count} features`;
    locationSelect.innerHTML = '<option value="">Choose a neighbourhood</option>';
    data.locations.forEach((location) => {
      const option = document.createElement("option");
      option.value = location;
      option.textContent = location.replace(/\b\w/g, c => c.toUpperCase());
      locationSelect.appendChild(option);
    });
    const preferred = data.locations.find(x => x === "indira nagar") || data.locations[0];
    if (preferred) locationSelect.value = preferred;
  } catch (error) {
    document.getElementById("status-dot").style.background = "#d45b5b";
    document.getElementById("status-text").textContent = "Model unavailable";
    locationSelect.innerHTML = '<option value="">Could not load locations</option>';
    errorBox.textContent = error.message;
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.textContent = "";
  button.disabled = true;
  button.querySelector("span").textContent = "Running prediction…";
  const payload = {
    location: locationSelect.value,
    total_sqft: Number(document.getElementById("sqft").value),
    bath: Number(document.getElementById("bath").value),
    bhk: Number(document.getElementById("bhk").value)
  };
  try {
    const result = await getJSON("/api/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    document.getElementById("empty-state").hidden = true;
    document.getElementById("result-state").hidden = false;
    document.getElementById("price-lakhs").textContent =
      `₹${result.predicted_price_lakhs.toLocaleString("en-IN", {maximumFractionDigits: 2})} lakh`;
    document.getElementById("price-crore").textContent =
      `₹${result.predicted_price_crores.toLocaleString("en-IN", {maximumFractionDigits: 3})} crore`;
    document.getElementById("out-location").textContent = result.location;
    document.getElementById("out-sqft").textContent = `${result.total_sqft.toLocaleString("en-IN")} sq ft`;
    document.getElementById("out-config").textContent = `${result.bhk} BHK · ${result.bath} bath`;
    document.getElementById("request-id").textContent = `Request ID: ${result.request_id} · Model ${result.model_version}`;
  } catch (error) {
    errorBox.textContent = error.message;
  } finally {
    button.disabled = false;
    button.querySelector("span").textContent = "Calculate estimated price";
  }
});

initialize();
