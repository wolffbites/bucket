document.addEventListener("DOMContentLoaded", () => {
    // Tabs
    const tabButtons = document.querySelectorAll(".tab-button");
    const tabContents = document.querySelectorAll(".tab-content");

    tabButtons.forEach(btn => {
        btn.addEventListener("click", () => {
            const target = btn.getAttribute("data-target");

            tabButtons.forEach(b => b.classList.remove("active"));
            tabContents.forEach(c => c.classList.remove("active"));

            btn.classList.add("active");
            const el = document.querySelector(target);
            if (el) el.classList.add("active");
        });
    });

    // Editierbare Zellen -> Änderungen speichern
    const editableCells = document.querySelectorAll("td[contenteditable='true']");

    editableCells.forEach(cell => {
        cell.addEventListener("blur", async (event) => {
            const td = event.target;
            const tr = td.closest("tr");
            const entityType = tr.getAttribute("data-entity-type");
            const id = tr.getAttribute("data-id");
            const field = td.getAttribute("data-field");
            const value = td.innerText.trim();

            if (!entityType || !id || !field) return;

            try {
                const response = await fetch("/api/update", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        entityType,
                        id,
                        field,
                        value
                    })
                });

                if (!response.ok) {
                    console.error("Update failed", response.statusText);
                    td.style.backgroundColor = "#ffd6d6"; // Fehlerfarbe
                } else {
                    td.style.backgroundColor = "#e4ffe4"; // kurz grün
                    setTimeout(() => {
                        td.style.backgroundColor = "";
                    }, 300);
                }
            } catch (e) {
                console.error("Update error", e);
                td.style.backgroundColor = "#ffd6d6";
            }
        });
    });
});
