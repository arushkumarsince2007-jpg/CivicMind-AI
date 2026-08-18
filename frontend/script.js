const form = document.getElementById("uploadForm");
const loading = document.getElementById("loading");
const draftSection = document.getElementById("draftSection");
const resultSection = document.getElementById("resultSection");

let complaintId = null;

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const file = document.getElementById("image").files[0];
    const location = document.getElementById("location").value;

    const formData = new FormData();
    formData.append("file", file);
    formData.append("location", location);

    loading.style.display = "block";
    draftSection.style.display = "none";
    resultSection.style.display = "none";

    const response = await fetch("http://127.0.0.1:8000/report/", {
        method: "POST",
        body: formData
    });

    const data = await response.json();
    loading.style.display = "none";

    if (data.error) {
        alert(data.error);
        return;
    }

    complaintId = data.complaint_id;
    document.getElementById("draftText").value = data.complaint_text;

    draftSection.style.display = "block";
});

document.getElementById("approveBtn").addEventListener("click", async () => {

    const updatedText = document.getElementById("draftText").value;

    const response = await fetch("http://127.0.0.1:8000/approve/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            complaint_id: complaintId,
            updated_text: updatedText
        })
    });

    const data = await response.json();

    document.getElementById("complaintId").innerText = data.complaint_id;
    document.getElementById("authority").innerText = data.authority;
    document.getElementById("status").innerText = data.status;

    draftSection.style.display = "none";
    resultSection.style.display = "block";
});