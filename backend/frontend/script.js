const API = "http://localhost:5000";

function addStudent() {
    const name = document.getElementById("name").value;
    const roll = document.getElementById("roll").value;

    console.log("Sending:", name, roll);

    fetch(API + "/add_student", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name, roll })
    })
    .then(res => res.text())
    .then(data => {
        console.log("Response:", data);
        alert(data);
        loadStudents();
    })
    .catch(err => console.error("Error:", err));
}

function loadStudents() {
    fetch(API + "/students")
    .then(res => res.json())
    .then(data => {
        console.log("Students:", data);

        const list = document.getElementById("studentList");
        list.innerHTML = "";

        data.forEach(student => {
            const li = document.createElement("li");
            li.innerText = `${student.name} (${student.roll})`;
            list.appendChild(li);
        });
    })
    .catch(err => console.error("Error:", err));
}

loadStudents();