// ==============================
// Current Date
// ==============================

const dateElement = document.getElementById("currentDate");

if (dateElement) {

    const today = new Date();

    const options = {
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric"
    };

    dateElement.textContent =
        today.toLocaleDateString("en-US", options);
}


// ==============================
// Nutrition Chart
// ==============================

const chartCanvas =
    document.getElementById("nutritionChart");

if (chartCanvas) {

    const ctx = chartCanvas.getContext("2d");

    new Chart(ctx, {

        type: "line",

        data: {

            labels: [
                "Mon",
                "Tue",
                "Wed",
                "Thu",
                "Fri",
                "Sat",
                "Sun"
            ],

            datasets: [

                {
                    label: "Calories",

                    data: [
                        1650,
                        1820,
                        1490,
                        1750,
                        1450,
                        1600,
                        1450
                    ],

                    borderColor: "#16a34a",

                    backgroundColor:
                        "rgba(22, 163, 74, 0.08)",

                    borderWidth: 3,

                    fill: true,

                    tension: 0.4,

                    pointRadius: 4,

                    pointHoverRadius: 7
                }

            ]
        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {
                    display: false
                }

            },

            scales: {

                y: {

                    beginAtZero: false,

                    grid: {
                        color: "#eef1ef"
                    },

                    ticks: {
                        font: {
                            size: 10
                        }
                    }
                },

                x: {

                    grid: {
                        display: false
                    },

                    ticks: {
                        font: {
                            size: 10
                        }
                    }
                }

            }
        }

    });
}


// ==============================
// Meal Modal
// ==============================

function openMealModal() {

    const modal =
        document.getElementById("mealModal");

    if (modal) {
        modal.classList.add("show");
    }
}


function closeMealModal() {

    const modal =
        document.getElementById("mealModal");

    if (modal) {
        modal.classList.remove("show");
    }
}


function selectMeal(mealType) {

    closeMealModal();

    alert(
        mealType +
        " selected. Food tracking will be connected in the Meal Tracker module."
    );
}


// Close modal when clicking outside

const mealModal =
    document.getElementById("mealModal");

if (mealModal) {

    mealModal.addEventListener("click", function(event) {

        if (event.target === mealModal) {
            closeMealModal();
        }

    });
}


// ==============================
// Mobile Sidebar
// ==============================

const menuBtn =
    document.getElementById("menuBtn");

const sidebar =
    document.getElementById("sidebar");

const overlay =
    document.getElementById("overlay");


if (menuBtn) {

    menuBtn.addEventListener("click", function() {

        sidebar.classList.toggle("open");

        overlay.classList.toggle("show");

    });
}


if (overlay) {

    overlay.addEventListener("click", function() {

        sidebar.classList.remove("open");

        overlay.classList.remove("show");

    });
}