// Gym Plan Chatbot - Frontend Logic

let conversationState = {};
let lastGeneratedPlan = null;
let lastGeneratedDietPlan = null;
let dietSelections = {}; // { "Breakfast": Set([0, 2, 5]), ... }

const chatMessages = document.getElementById("chatMessages");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");

// Initialize chat on load
window.addEventListener("DOMContentLoaded", () => {
    sendToAPI("");
    userInput.focus();
});

// Send on Enter key
userInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !sendBtn.disabled) {
        sendMessage();
    }
});

function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    appendMessage(text, "user");
    userInput.value = "";
    sendToAPI(text);
}

async function sendToAPI(message) {
    sendBtn.disabled = true;
    userInput.disabled = true;

    showTypingIndicator();

    try {
        const res = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                message: message,
                state: conversationState,
            }),
        });

        const data = await res.json();
        conversationState = data.state;

        removeTypingIndicator();

        if (data.plan) {
            lastGeneratedPlan = data.plan;
            appendMessage(data.reply, "bot");
            renderWorkoutPlan(data.plan);
        } else {
            appendMessage(data.reply, "bot");
        }

        if (data.diet_plan) {
            lastGeneratedDietPlan = data.diet_plan;
            renderDietPlan(data.diet_plan);
        }
    } catch (err) {
        removeTypingIndicator();
        appendMessage("Connection error. Please make sure the server is running.", "bot");
    }

    sendBtn.disabled = false;
    userInput.disabled = false;
    userInput.focus();
}

// Quick-reply button definitions keyed by phrase found in bot message
const QUICK_REPLIES = [
    { match: "how old are you",        options: null },
    { match: "what is your gender",    options: ["Male", "Female"] },
    { match: "what is your height",    options: null },
    { match: "what is your weight",    options: null },
    { match: "what is your fitness level", options: ["Beginner", "Intermediate", "Advanced"] },
    { match: "what is your fitness goal",  options: ["Muscle Gain", "Fat Loss", "Maintenance"] },
    { match: "how many days per week", options: ["2", "3", "4", "5", "6"] },
    { match: "what is your food preference", options: ["Veg", "Non-Veg"] },
    { match: "how many meals per day", options: ["3", "4", "5"] },
    { match: "daily calorie target",   options: ["Auto", "1800", "2000", "2500"] },
    { match: "does this look correct", options: ["Yes", "No"] },
];

function getQuickReplies(text) {
    const lower = text.toLowerCase();
    for (const qr of QUICK_REPLIES) {
        if (lower.includes(qr.match) && qr.options) {
            return qr.options;
        }
    }
    return null;
}

function appendMessage(text, sender) {
    const div = document.createElement("div");
    div.classList.add("message", sender);
    div.innerHTML = formatText(text);
    chatMessages.appendChild(div);

    // Add quick-reply buttons for bot messages
    if (sender === "bot") {
        const options = getQuickReplies(text);
        if (options) {
            const btnContainer = document.createElement("div");
            btnContainer.classList.add("quick-replies");
            for (const opt of options) {
                const btn = document.createElement("button");
                btn.classList.add("quick-reply-btn");
                btn.textContent = opt;
                btn.addEventListener("click", () => {
                    // Remove all quick-reply containers once one is clicked
                    document.querySelectorAll(".quick-replies").forEach(el => el.remove());
                    quickSend(opt);
                });
                btnContainer.appendChild(btn);
            }
            chatMessages.appendChild(btnContainer);
        }
    }

    scrollToBottom();
}

function formatText(text) {
    // Convert **bold** to <strong>
    text = text.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
    // Convert newlines to <br>
    text = text.replace(/\n/g, "<br>");
    // Convert bullet points
    text = text.replace(/^• /gm, "&bull; ");
    return text;
}

function showTypingIndicator() {
    const div = document.createElement("div");
    div.classList.add("typing-indicator");
    div.id = "typingIndicator";
    div.innerHTML = "<span></span><span></span><span></span>";
    chatMessages.appendChild(div);
    scrollToBottom();
}

function removeTypingIndicator() {
    const el = document.getElementById("typingIndicator");
    if (el) el.remove();
}

function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// --- Workout Plan Rendering ---

function renderWorkoutPlan(plan) {
    const div = document.createElement("div");
    div.classList.add("message", "bot", "workout-plan");

    let html = "";

    // User Summary
    const s = plan.user_summary;
    html += `<div class="plan-section">`;
    html += `<div class="plan-section-title">Your Profile</div>`;
    html += `<div class="user-summary">`;
    html += `<div><span>Age:</span> <strong>${s.age} years</strong></div>`;
    html += `<div><span>Height:</span> <strong>${s.height_cm} cm</strong></div>`;
    html += `<div><span>Weight:</span> <strong>${s.weight_kg} kg</strong></div>`;
    html += `<div><span>BMI:</span> <strong>${s.bmi} (${s.bmi_category})</strong></div>`;
    html += `<div><span>Level:</span> <strong>${capitalize(s.fitness_level)}</strong></div>`;
    html += `<div><span>Goal:</span> <strong>${s.goal}</strong></div>`;
    html += `</div></div>`;

    // Warm-up
    html += `<div class="plan-section">`;
    html += `<div class="info-box"><strong>Warm-up:</strong> ${plan.warmup}</div>`;
    html += `</div>`;

    // Weekly Plan
    html += `<div class="plan-section">`;
    html += `<div class="plan-section-title">Weekly Workout Plan (${s.days_per_week} days)</div>`;

    for (const day of plan.weekly_plan) {
        html += `<div class="day-card">`;
        html += `<div class="day-header" onclick="toggleDay(this)">`;
        html += `<span>${day.day}: ${day.label}</span>`;
        html += `<span class="toggle-icon">&#9660;</span>`;
        html += `</div>`;
        html += `<div class="day-body">`;
        html += `<table class="exercise-table">`;
        html += `<thead><tr><th>Exercise</th><th>Sets</th><th>Reps/Duration</th><th>Rest</th></tr></thead>`;
        html += `<tbody>`;

        for (const ex of day.exercises) {
            if (ex.type === "cardio") {
                html += `<tr>`;
                html += `<td>${ex.exercise} <span class="badge badge-cardio">Cardio</span></td>`;
                html += `<td>-</td>`;
                html += `<td>${ex.duration}</td>`;
                html += `<td>-</td>`;
                html += `</tr>`;
            } else {
                html += `<tr>`;
                html += `<td>${ex.exercise} <span class="badge badge-strength">Strength</span></td>`;
                html += `<td>${ex.sets}</td>`;
                html += `<td>${ex.reps}</td>`;
                html += `<td>${ex.rest}</td>`;
                html += `</tr>`;
            }
        }

        html += `</tbody></table>`;
        html += `</div></div>`;
    }
    html += `</div>`;

    // Cool-down
    html += `<div class="plan-section">`;
    html += `<div class="info-box"><strong>Cool-down:</strong> ${plan.cooldown}</div>`;
    html += `</div>`;

    // Rest Days
    html += `<div class="plan-section">`;
    html += `<div class="info-box"><strong>Rest Days:</strong> ${plan.rest_days}</div>`;
    html += `</div>`;

    // Tips
    html += `<div class="plan-section">`;
    html += `<div class="plan-section-title">Tips & Recommendations</div>`;
    html += `<ul class="tip-list">`;
    for (const tip of plan.tips) {
        html += `<li>${tip}</li>`;
    }
    html += `</ul></div>`;

    // Action buttons
    html += `<div class="plan-actions">`;
    html += `<button class="plan-action-btn primary" onclick="downloadPlan()">Download Plan</button>`;
    html += `<button class="plan-action-btn" onclick="quickSend('regenerate')">Regenerate Plan</button>`;
    html += `<button class="plan-action-btn" onclick="quickSend('restart')">Start Over</button>`;
    html += `</div>`;

    div.innerHTML = html;
    chatMessages.appendChild(div);
    scrollToBottom();
}

// --- Diet Plan: Helper Functions ---

function computeMealMacros(meal, selectedSet) {
    let cal = 0, protein = 0, carbs = 0, fat = 0;
    for (const idx of selectedSet) {
        const item = meal.options[idx];
        if (item) {
            cal += item.calories;
            protein += item.protein_g;
            carbs += item.carbs_g;
            fat += item.fat_g;
        }
    }
    return { cal, protein, carbs, fat };
}

function getCalorieColorClass(actual, target) {
    if (target === 0) return "calorie-warn";
    const ratio = actual / target;
    return (ratio >= 0.9 && ratio <= 1.1) ? "calorie-good" : "calorie-warn";
}

function buildCalorieBar(meal, selectedSet) {
    const macros = computeMealMacros(meal, selectedSet);
    const target = meal.target_calories;
    const pct = target > 0 ? Math.min((macros.cal / target) * 100, 150) : 0;
    const colorClass = getCalorieColorClass(macros.cal, target);
    return `<div class="calorie-bar-track"><div class="calorie-bar-fill ${colorClass}" style="width:${Math.min(pct, 100)}%"></div></div>`;
}

function buildMealSubtotal(meal, selectedSet) {
    const m = computeMealMacros(meal, selectedSet);
    const colorClass = getCalorieColorClass(m.cal, meal.target_calories);
    return `<span class="${colorClass}">${m.cal} kcal</span> &bull; P: ${m.protein}g &bull; C: ${m.carbs}g &bull; F: ${m.fat}g`;
}

function buildSummaryHTML(dietPlan) {
    let totalCal = 0, totalProtein = 0, totalCarbs = 0, totalFat = 0;
    for (const [mealName, meal] of Object.entries(dietPlan.meals)) {
        const sel = dietSelections[mealName] || new Set();
        const m = computeMealMacros(meal, sel);
        totalCal += m.cal;
        totalProtein += m.protein;
        totalCarbs += m.carbs;
        totalFat += m.fat;
    }
    const colorClass = getCalorieColorClass(totalCal, dietPlan.total_calories);
    let html = "";
    html += `<div><span>Goal:</span> <strong>${dietPlan.goal}</strong></div>`;
    html += `<div><span>Preference:</span> <strong>${dietPlan.diet_preference}</strong></div>`;
    html += `<div><span>Target Calories:</span> <strong>${dietPlan.total_calories} kcal</strong></div>`;
    html += `<div><span>Selected Calories:</span> <strong class="${colorClass}">${totalCal} kcal</strong></div>`;
    html += `<div><span>Protein:</span> <strong>${totalProtein}g</strong></div>`;
    html += `<div><span>Carbs:</span> <strong>${totalCarbs}g</strong></div>`;
    html += `<div><span>Fat:</span> <strong>${totalFat}g</strong></div>`;
    html += `<div><span>Meals/Day:</span> <strong>${dietPlan.meals_per_day}</strong></div>`;
    return html;
}

// --- Diet Plan Rendering ---

function renderDietPlan(dietPlan) {
    // Initialize selections from suggested indices
    dietSelections = {};
    for (const [mealName, meal] of Object.entries(dietPlan.meals)) {
        dietSelections[mealName] = new Set(meal.suggested_indices);
    }

    const div = document.createElement("div");
    div.classList.add("message", "bot", "workout-plan", "diet-plan");

    let html = "";

    // Diet Summary (dynamic)
    html += `<div class="plan-section">`;
    html += `<div class="plan-section-title diet-title">Daily Diet Plan</div>`;
    html += `<div class="user-summary diet-summary" id="dietSummaryGrid">`;
    html += buildSummaryHTML(dietPlan);
    html += `</div></div>`;

    // Meal Cards
    html += `<div class="plan-section">`;
    html += `<div class="plan-section-title diet-title">Your Meals <span style="font-size:11px;font-weight:400;color:#8892b0;">(check/uncheck to customize)</span></div>`;

    for (const [mealName, meal] of Object.entries(dietPlan.meals)) {
        const sel = dietSelections[mealName];
        const macros = computeMealMacros(meal, sel);
        const colorClass = getCalorieColorClass(macros.cal, meal.target_calories);
        const safeMealName = mealName.replace(/[^a-zA-Z0-9]/g, "_");

        html += `<div class="day-card meal-card">`;
        html += `<div class="day-header meal-header" onclick="toggleDay(this)">`;
        html += `<span id="mealHeader_${safeMealName}">${mealName} (<span class="${colorClass}">${macros.cal}</span> / ${meal.target_calories} kcal)</span>`;
        html += `<span class="toggle-icon">&#9660;</span>`;
        html += `</div>`;
        html += `<div class="day-body">`;

        // Calorie bar
        html += `<div class="calorie-bar-container" id="calorieBar_${safeMealName}">`;
        html += buildCalorieBar(meal, sel);
        html += `</div>`;

        // Food table with checkboxes
        html += `<table class="exercise-table meal-table">`;
        html += `<thead><tr><th></th><th>Food Item</th><th>Qty</th><th>Calories</th><th>Protein</th><th class="hide-mobile">Carbs</th><th class="hide-mobile">Fat</th></tr></thead>`;
        html += `<tbody>`;

        for (let i = 0; i < meal.options.length; i++) {
            const item = meal.options[i];
            const checked = sel.has(i);
            const rowClass = checked ? "food-row-selected" : "food-row-unselected";

            html += `<tr class="${rowClass}" id="foodRow_${safeMealName}_${i}">`;
            html += `<td><input type="checkbox" class="food-checkbox" data-meal="${mealName}" data-index="${i}" ${checked ? "checked" : ""} onchange="onFoodToggle(this)"></td>`;
            html += `<td>${item.name}</td>`;
            html += `<td>${item.quantity} ${item.unit}</td>`;
            html += `<td>${item.calories} kcal</td>`;
            html += `<td>${item.protein_g}g</td>`;
            html += `<td class="hide-mobile">${item.carbs_g}g</td>`;
            html += `<td class="hide-mobile">${item.fat_g}g</td>`;
            html += `</tr>`;
        }

        html += `</tbody></table>`;

        // Meal subtotal
        html += `<div class="meal-subtotal" id="mealSubtotal_${safeMealName}">`;
        html += buildMealSubtotal(meal, sel);
        html += `</div>`;

        html += `</div></div>`;
    }
    html += `</div>`;

    // Health Tip
    html += `<div class="plan-section">`;
    html += `<div class="info-box diet-tip-box"><strong>Health Tip:</strong> ${dietPlan.health_tip}</div>`;
    html += `</div>`;

    div.innerHTML = html;
    chatMessages.appendChild(div);
    scrollToBottom();
}

// --- Food Toggle Handler ---

function onFoodToggle(checkbox) {
    const mealName = checkbox.dataset.meal;
    const index = parseInt(checkbox.dataset.index);
    const safeMealName = mealName.replace(/[^a-zA-Z0-9]/g, "_");

    if (!dietSelections[mealName]) {
        dietSelections[mealName] = new Set();
    }

    // Update selection set
    if (checkbox.checked) {
        dietSelections[mealName].add(index);
    } else {
        dietSelections[mealName].delete(index);
    }

    // Toggle row styling
    const row = document.getElementById(`foodRow_${safeMealName}_${index}`);
    if (row) {
        row.className = checkbox.checked ? "food-row-selected" : "food-row-unselected";
    }

    // Get meal data
    const meal = lastGeneratedDietPlan.meals[mealName];
    const sel = dietSelections[mealName];

    // Update meal header calories
    const macros = computeMealMacros(meal, sel);
    const colorClass = getCalorieColorClass(macros.cal, meal.target_calories);
    const headerEl = document.getElementById(`mealHeader_${safeMealName}`);
    if (headerEl) {
        headerEl.innerHTML = `${mealName} (<span class="${colorClass}">${macros.cal}</span> / ${meal.target_calories} kcal)`;
    }

    // Update calorie bar
    const barEl = document.getElementById(`calorieBar_${safeMealName}`);
    if (barEl) {
        barEl.innerHTML = buildCalorieBar(meal, sel);
    }

    // Update meal subtotal
    const subtotalEl = document.getElementById(`mealSubtotal_${safeMealName}`);
    if (subtotalEl) {
        subtotalEl.innerHTML = buildMealSubtotal(meal, sel);
    }

    // Update overall summary
    const summaryEl = document.getElementById("dietSummaryGrid");
    if (summaryEl) {
        summaryEl.innerHTML = buildSummaryHTML(lastGeneratedDietPlan);
    }
}

function toggleDay(header) {
    const body = header.nextElementSibling;
    header.classList.toggle("collapsed");
    body.classList.toggle("collapsed");
}

function quickSend(text) {
    userInput.value = text;
    sendMessage();
}

function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}

// --- Download Plan ---

function downloadPlan() {
    if (!lastGeneratedPlan) return;
    const plan = lastGeneratedPlan;
    const s = plan.user_summary;

    let html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>My Workout & Diet Plan - ${s.goal}</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #fff; color: #1a1a2e; padding: 40px; max-width: 900px; margin: 0 auto; }
  h1 { font-size: 28px; color: #e94560; margin-bottom: 4px; }
  .subtitle { color: #666; font-size: 14px; margin-bottom: 30px; }
  h2 { font-size: 18px; color: #0f3460; margin: 24px 0 10px; padding-bottom: 6px; border-bottom: 2px solid #e94560; }
  h2.diet-heading { border-bottom-color: #2ecc71; color: #1a7a42; }
  .profile-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px 24px; margin-bottom: 20px; font-size: 14px; }
  .profile-grid span { color: #666; }
  .profile-grid strong { color: #1a1a2e; }
  .info-box { background: #f4f6fb; border-left: 4px solid #0f3460; padding: 10px 14px; border-radius: 0 6px 6px 0; font-size: 14px; color: #333; margin-bottom: 12px; }
  .info-box.diet-info { border-left-color: #2ecc71; }
  .day-title { background: #0f3460; color: #fff; padding: 10px 16px; border-radius: 6px 6px 0 0; font-size: 15px; font-weight: 700; margin-top: 16px; }
  .meal-title { background: #27ae60; }
  table { width: 100%; border-collapse: collapse; margin-bottom: 16px; font-size: 13px; }
  th { text-align: left; padding: 8px 12px; background: #f4f6fb; color: #555; font-size: 11px; text-transform: uppercase; letter-spacing: 0.5px; border-bottom: 2px solid #ddd; }
  td { padding: 8px 12px; border-bottom: 1px solid #eee; }
  tr:hover td { background: #fafafa; }
  .badge { display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 10px; font-weight: 700; margin-left: 6px; }
  .badge-cardio { background: #e0f7fa; color: #0097a7; }
  .badge-strength { background: #fce4ec; color: #c62828; }
  .tips { list-style: none; padding: 0; }
  .tips li { padding: 6px 0; padding-left: 22px; position: relative; font-size: 14px; color: #444; }
  .tips li::before { content: "\\2714"; position: absolute; left: 0; color: #e94560; }
  .meal-subtotal { text-align: right; font-size: 13px; color: #27ae60; font-weight: 600; padding: 6px 12px; }
  .divider { border: none; border-top: 3px solid #eee; margin: 40px 0; }
  .footer { margin-top: 30px; padding-top: 16px; border-top: 1px solid #ddd; font-size: 12px; color: #999; text-align: center; }
  @media print { body { padding: 20px; } .day-title, .meal-title { -webkit-print-color-adjust: exact; print-color-adjust: exact; } }
</style>
</head>
<body>

<h1>My Workout & Diet Plan</h1>
<p class="subtitle">Generated by Gym Plan Chatbot</p>

<h2>Your Profile</h2>
<div class="profile-grid">
  <div><span>Age:</span> <strong>${s.age} years</strong></div>
  <div><span>Height:</span> <strong>${s.height_cm} cm</strong></div>
  <div><span>Weight:</span> <strong>${s.weight_kg} kg</strong></div>
  <div><span>BMI:</span> <strong>${s.bmi} (${s.bmi_category})</strong></div>
  <div><span>Level:</span> <strong>${capitalize(s.fitness_level)}</strong></div>
  <div><span>Goal:</span> <strong>${s.goal}</strong></div>
</div>

<div class="info-box"><strong>Warm-up:</strong> ${plan.warmup}</div>

<h2>Weekly Workout Plan (${s.days_per_week} days/week)</h2>`;

    for (const day of plan.weekly_plan) {
        html += `\n<div class="day-title">${day.day}: ${day.label}</div>
<table>
<thead><tr><th>Exercise</th><th>Sets</th><th>Reps / Duration</th><th>Rest</th></tr></thead>
<tbody>`;
        for (const ex of day.exercises) {
            if (ex.type === "cardio") {
                html += `\n<tr><td>${ex.exercise} <span class="badge badge-cardio">Cardio</span></td><td>-</td><td>${ex.duration}</td><td>-</td></tr>`;
            } else {
                html += `\n<tr><td>${ex.exercise} <span class="badge badge-strength">Strength</span></td><td>${ex.sets}</td><td>${ex.reps}</td><td>${ex.rest}</td></tr>`;
            }
        }
        html += `\n</tbody></table>`;
    }

    html += `
<div class="info-box"><strong>Cool-down:</strong> ${plan.cooldown}</div>
<div class="info-box"><strong>Rest Days:</strong> ${plan.rest_days}</div>

<h2>Tips & Recommendations</h2>
<ul class="tips">`;
    for (const tip of plan.tips) {
        html += `\n  <li>${tip}</li>`;
    }
    html += `
</ul>`;

    // Diet Plan section — only include checked foods
    if (lastGeneratedDietPlan) {
        const d = lastGeneratedDietPlan;

        // Compute totals from selections
        let totalCal = 0, totalProtein = 0, totalCarbs = 0, totalFat = 0;
        for (const [mealName, meal] of Object.entries(d.meals)) {
            const sel = dietSelections[mealName] || new Set();
            const m = computeMealMacros(meal, sel);
            totalCal += m.cal;
            totalProtein += m.protein;
            totalCarbs += m.carbs;
            totalFat += m.fat;
        }

        html += `
<hr class="divider">
<h2 class="diet-heading">Daily Diet Plan</h2>
<div class="profile-grid">
  <div><span>Goal:</span> <strong>${d.goal}</strong></div>
  <div><span>Preference:</span> <strong>${d.diet_preference}</strong></div>
  <div><span>Target:</span> <strong>${d.total_calories} kcal</strong></div>
  <div><span>Selected:</span> <strong>${totalCal} kcal</strong></div>
  <div><span>Protein:</span> <strong>${totalProtein}g</strong></div>
  <div><span>Meals/Day:</span> <strong>${d.meals_per_day}</strong></div>
</div>`;

        for (const [mealName, meal] of Object.entries(d.meals)) {
            const sel = dietSelections[mealName] || new Set();
            if (sel.size === 0) continue;

            const m = computeMealMacros(meal, sel);

            html += `\n<div class="day-title meal-title">${mealName} (${m.cal} kcal)</div>
<table>
<thead><tr><th>Food Item</th><th>Quantity</th><th>Calories</th><th>Protein</th></tr></thead>
<tbody>`;
            for (const idx of sel) {
                const item = meal.options[idx];
                if (item) {
                    html += `\n<tr><td>${item.name}</td><td>${item.quantity} ${item.unit}</td><td>${item.calories} kcal</td><td>${item.protein_g}g</td></tr>`;
                }
            }
            html += `\n</tbody></table>`;
            html += `\n<div class="meal-subtotal">${m.cal} kcal &bull; P: ${m.protein}g &bull; C: ${m.carbs}g &bull; F: ${m.fat}g</div>`;
        }

        html += `\n<div class="info-box diet-info"><strong>Health Tip:</strong> ${d.health_tip}</div>`;
    }

    html += `
<div class="footer">Generated by Gym Plan Chatbot &mdash; ${new Date().toLocaleDateString()}</div>
</body>
</html>`;

    const blob = new Blob([html], { type: "text/html" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `workout-diet-plan-${s.goal.toLowerCase().replace(/\s+/g, "-")}.html`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}
