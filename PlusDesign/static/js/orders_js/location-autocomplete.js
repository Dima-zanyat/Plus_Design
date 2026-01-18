document.addEventListener("DOMContentLoaded", function () {

    const input = document.getElementById("location");
    const list = document.getElementById("location-list");

    let timer = null;
    let selectedIndex = -1;

    function updateActiveItem() {
        const items = list.querySelectorAll(".autocomplete-item");
        items.forEach((item, index) => {
            item.classList.toggle("active", index === selectedIndex);
        });
    }

    input.addEventListener("input", function () {
        const query = this.value.trim();

        clearTimeout(timer);
        selectedIndex = -1;

        if (query.length < 2) {
            list.innerHTML = "";
            return;
        }

        timer = setTimeout(() => {

            fetch("/api/dadata/address/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrftoken
                },
                body: JSON.stringify({ query: query, count: 10 })
            })
            .then(response => response.json())
            .then(data => {
                list.innerHTML = "";
                if (!data.suggestions) return;

                data.suggestions.forEach((item, index) => {
                    const el = document.createElement("div");
                    el.classList.add("autocomplete-item");
                    el.textContent = item.value;

                    el.onclick = () => {
                        input.value = item.value;
                        list.innerHTML = "";
                        selectedIndex = -1;
                    };

                    list.appendChild(el);
                });
            })
            .catch(err => console.error("Ошибка:", err));

        }, 300);
    });

    input.addEventListener("keydown", function(e) {
        const items = list.querySelectorAll(".autocomplete-item");
        if (!items.length) return;

        if (e.key === "ArrowDown") {
            e.preventDefault();
            selectedIndex = (selectedIndex + 1) % items.length;
            updateActiveItem();
            items[selectedIndex].scrollIntoView({ block: "nearest" });
        }
        else if (e.key === "ArrowUp") {
            e.preventDefault();
            selectedIndex = (selectedIndex - 1 + items.length) % items.length;
            updateActiveItem();
            items[selectedIndex].scrollIntoView({ block: "nearest" });
        }
        else if (e.key === "Enter") {
            if (selectedIndex >= 0 && selectedIndex < items.length) {
                e.preventDefault();
                input.value = items[selectedIndex].textContent;
                list.innerHTML = "";
                selectedIndex = -1;
            }
        }
    });

    document.addEventListener("click", function (e) {
        if (!input.contains(e.target)) list.innerHTML = "";
    });

});
