const API = "http://localhost:5000";

function addStudent() {
    const name = document.getElementById("name").value.trim();
    const roll = document.getElementById("roll").value.trim();

    if (name === "" || roll === "") {
        alert("⚠️ Name and Roll number cannot be empty!");
        return;
    }

    fetch(API + "/add_student", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name, roll })
    })
    .then(res => res.text())
    .then(data => {
        alert(data);
        loadStudents();
    });
}

function loadStudents() {
    fetch(API + "/students")
    .then(res => res.json())
    .then(data => {
        const list = document.getElementById("studentList");
        list.innerHTML = "";

        data.forEach(student => {
            const li = document.createElement("li");

            li.innerHTML = `
    <span>${student.name} (${student.roll})</span>
    <button class="delete-btn" onclick="deleteStudent('${student.roll}')">🗑️</button>
`;

            list.appendChild(li);
        });
    });
}

function deleteStudent(roll) {
    fetch(API + "/delete_student", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ roll })
    })
    .then(res => res.text())
    .then(data => {
        alert(data);
        loadStudents();
    });
}