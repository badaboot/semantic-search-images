let currentUuid = null;
// TODO: revisit whether to use id or filepath
let currentFilePath = null;
async function search() {
    const q = document.getElementById("query").value;
    const res = await fetch(`search?q=${encodeURIComponent(q)}`,
    );
    const data = await res.json();
    const container = document.getElementById("results");
    container.innerHTML = "";
    if (data.length === 0) {
        container.innerHTML = "<p>No results found.</p>";
        return;
    }
    data.forEach((item) => {
        const card = document.createElement('div');
        card.className = 'card';
        card.innerHTML = `
                    <img src="/image?path=${encodeURIComponent(item.filepath)}" />
                    <span>${(item.certainty * 100)}</span>
                    <p>${item.description}</p>
                `;
        card.onclick = () => openModal(item);
        container.appendChild(card);
    });

}

document.getElementById("query").addEventListener("keydown", (e) => {
    if (e.key === "Enter") search();
});
function openModal(item) {
    currentUuid = item.uuid;
    currentFilePath = item.filepath;
    document.getElementById("modal-img").src =
        `/image?path=${encodeURIComponent(item.filepath)}`;
    document.getElementById("modal-description").value = item.description;
    document.getElementById("save-status").textContent = "";
    document.getElementById("modal").classList.add("open");
}

function closeModal() {
    document.getElementById("modal").classList.remove("open");
    currentUuid = null;
    currentFilePath = null;
}

async function saveDescription() {
    const description = document.getElementById("modal-description").value;
    const res = await fetch(`/update/${currentUuid}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ description }),
    });
    if (res.ok) {
        document.getElementById("save-status").textContent = "Saved!";
        setTimeout(
            () => (document.getElementById("save-status").textContent = ""),
            2000,
        );
        // update the description in the results list        
        // Selects the first img element where the id ends with 'x'
        const fileName = currentFilePath.split('/').pop();
        const img = document.querySelector(`.card img[src$='${fileName}']`);
        img.parentElement.lastElementChild.textContent = description;
    } else {
        document.getElementById("save-status").textContent = "Error saving.";
        document.getElementById("save-status").style.color = "red";
    }
}

document.getElementById("query").addEventListener("keydown", (e) => {
    if (e.key === "Enter") search();
});

// close modal on backdrop click
document.getElementById("modal").addEventListener("click", (e) => {
    if (e.target === document.getElementById("modal")) closeModal();
});

// close modal on Escape
document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeModal();
});