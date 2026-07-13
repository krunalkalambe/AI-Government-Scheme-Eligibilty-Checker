async function checkEligibility() {

    const age = document.getElementById("age").value;
    const state = document.getElementById("state").value;
    const income = document.getElementById("income").value;
    const category = document.getElementById("category").value;
    const occupation = document.getElementById("occupation").value;
    const gender = document.getElementById("gender").value;
    const education = document.getElementById("education").value;

    const responseDiv = document.getElementById("response");

    responseDiv.innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-primary"></div>
            <p class="mt-2">AI is analyzing your profile...</p>
        </div>
    `;

    const profile = `
Age: ${age}
State: ${state}
Income: ${income}
Category: ${category}
Occupation: ${occupation}
Gender: ${gender}
Education: ${education}
`;

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                profile: profile
            })
        });

        const data = await response.json();

        responseDiv.innerHTML = `
            <div class="alert alert-success">
                ${data.response}
            </div>
        `;

        saveHistory(profile, data.response);

    }
    catch (error) {

        responseDiv.innerHTML = `
            <div class="alert alert-danger">
                Error connecting to AI service.
            </div>
        `;

        console.log(error);
    }
}

function saveHistory(profile, result) {

    let history =
        JSON.parse(localStorage.getItem("scheme_history")) || [];

    history.unshift({
        profile: profile,
        result: result,
        date: new Date().toLocaleString()
    });

    localStorage.setItem(
        "scheme_history",
        JSON.stringify(history)
    );
}

function loadHistory() {

    let history =
        JSON.parse(localStorage.getItem("scheme_history")) || [];

    let html = "";

    history.forEach((item, index) => {

        html += `
        <div class="card mb-3 shadow-sm">

            <div class="card-header bg-primary text-white">
                Search #${index + 1}
            </div>

            <div class="card-body">

                <p>
                    <strong>Date:</strong>
                    ${item.date}
                </p>

                <h6>Profile</h6>

                <pre>${item.profile}</pre>

                <hr>

                <h6>AI Recommendation</h6>

                <pre>${item.result}</pre>

            </div>

        </div>
        `;
    });

    const container =
        document.getElementById("historyContainer");

    if (container) {
        container.innerHTML = html;
    }
}

function downloadReport() {

    window.print();
}

function clearForm() {

    document.getElementById("age").value = "";
    document.getElementById("state").value = "";
    document.getElementById("income").value = "";
    document.getElementById("category").value = "General";
    document.getElementById("occupation").value = "Student";

    if (document.getElementById("gender"))
        document.getElementById("gender").value = "Male";

    if (document.getElementById("education"))
        document.getElementById("education").value = "Graduate";

    document.getElementById("response").innerHTML =
        "AI Result will appear here...";
}

function askAIQuestion() {

    const question =
        document.getElementById("question").value;

    document.getElementById("chatResult").innerHTML = `
        <div class="alert alert-info">
            <strong>Your Question:</strong><br>
            ${question}
        </div>
    `;
}

function selectScheme(type){

    document.getElementById("occupation").value = type;

    document.querySelectorAll(".scheme-card")
    .forEach(card => {
        card.classList.remove("active");
    });

    event.currentTarget.classList.add("active");

}