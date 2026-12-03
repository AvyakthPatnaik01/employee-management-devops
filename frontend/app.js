const API_URL = "/api/employees";

const form = document.getElementById("employee-form");
const employeeList = document.getElementById("employee-list");
const message = document.getElementById("message");

async function loadEmployees() {
    try {
        const response = await fetch(API_URL);
        if (!response.ok) throw new Error("Could not load employees");

        const employees = await response.json();
        employeeList.replaceChildren();

        employees.forEach(employee => {
            const row = document.createElement("tr");

            [
                employee.id,
                employee.name,
                employee.department,
                employee.salary
            ].forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            const actions = document.createElement("td");

            const editButton = document.createElement("button");
            editButton.textContent = "Edit";
            editButton.addEventListener("click", () => editEmployee(employee));

            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.className = "delete";
            deleteButton.addEventListener("click", () => deleteEmployee(employee.id));

            actions.append(editButton, deleteButton);
            row.appendChild(actions);
            employeeList.appendChild(row);
        });
    } catch (error) {
        showMessage(error.message, true);
    }
}

form.addEventListener("submit", async event => {
    event.preventDefault();

    const id = document.getElementById("employee-id").value;
    const employee = {
        name: document.getElementById("name").value.trim(),
        department: document.getElementById("department").value.trim(),
        salary: Number(document.getElementById("salary").value)
    };

    try {
        const response = await fetch(id ? `${API_URL}/${id}` : API_URL, {
            method: id ? "PUT" : "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(employee)
        });

        const result = await response.json();
        if (!response.ok) throw new Error(result.error || "Request failed");

        showMessage(result.message);
        resetForm();
        await loadEmployees();
    } catch (error) {
        showMessage(error.message, true);
    }
});

function editEmployee(employee) {
    document.getElementById("employee-id").value = employee.id;
    document.getElementById("name").value = employee.name;
    document.getElementById("department").value = employee.department;
    document.getElementById("salary").value = employee.salary;

    document.getElementById("form-title").textContent = "Edit Employee";
    document.getElementById("submit-button").textContent = "Update Employee";
    document.getElementById("cancel-button").hidden = false;

    window.scrollTo({ top: 0, behavior: "smooth" });
}

async function deleteEmployee(id) {
    if (!confirm("Are you sure you want to delete this employee?")) return;

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        const result = await response.json();
        if (!response.ok) throw new Error(result.error || "Delete failed");

        showMessage(result.message);
        await loadEmployees();
    } catch (error) {
        showMessage(error.message, true);
    }
}

function resetForm() {
    form.reset();
    document.getElementById("employee-id").value = "";
    document.getElementById("form-title").textContent = "Add Employee";
    document.getElementById("submit-button").textContent = "Add Employee";
    document.getElementById("cancel-button").hidden = true;
}

function showMessage(text, isError = false) {
    message.textContent = text;
    message.style.color = isError ? "#d92d20" : "#16803c";
}

document.getElementById("cancel-button").addEventListener("click", resetForm);
document.getElementById("refresh-button").addEventListener("click", loadEmployees);

loadEmployees();
