// Chart JS

const ctx = document.getElementById("myChart");

new Chart(ctx, {
    type: "bar",

    data: {
        labels: ["Total Works", "Completed", "Dispatched", "Paid"],

        datasets: [{
            label: "Work Report",

            data: [700, 500, 450, 300],

            backgroundColor: [
                "#2563eb",
                "#16a34a",
                "#f97316",
                "#dc2626"
            ],

            borderRadius: 10,
            barThickness: 50
        }]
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
                beginAtZero: true
            }
        }
    }
});

// Active Sidebar Menu

const menuItems = document.querySelectorAll(".sidebar a");

menuItems.forEach((item) => {

    item.addEventListener("click", function () {

        menuItems.forEach((nav) => {
            nav.classList.remove("active");
        });

        this.classList.add("active");

    });

});

// Search Function

const searchInput = document.getElementById("tableSearch");

searchInput.addEventListener("keyup", function () {

    let searchValue = this.value.toLowerCase();

    let rows = document.querySelectorAll("#workTable tbody tr");

    rows.forEach((row) => {

        let rowText = row.textContent.toLowerCase();

        if (rowText.includes(searchValue)) {

            row.style.display = "";

        } else {

            row.style.display = "none";

        }

    });

});

// Export Table to CSV

function exportTableToCSV() {

    let csv = [];

    let rows = document.querySelectorAll("#workTable tr");

    rows.forEach((row) => {

        let cols = row.querySelectorAll("td, th");

        let rowData = [];

        cols.forEach((col) => {

            rowData.push('"' + col.innerText + '"');

        });

        csv.push(rowData.join(","));

    });

    let csvString = csv.join("\n");

    let blob = new Blob([csvString], {
        type: "text/csv"
    });

    let link = document.createElement("a");

    link.href = window.URL.createObjectURL(blob);

    link.download = "recent_works.csv";

    document.body.appendChild(link);

    link.click();

    document.body.removeChild(link);

}