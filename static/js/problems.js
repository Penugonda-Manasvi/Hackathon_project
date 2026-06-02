function showToast(message){

    const toast =
    document.getElementById(
        "toast"
    );

    toast.innerText =
    message;

    toast.classList.add(
        "show"
    );

    setTimeout(() => {

        toast.classList.remove(
            "show"
        );

    },3000);
}

async function loadHackathons(){

    const response =
    await fetch(
        "/hackathon/get-all-hackathon"
    );

    const hackathons =
    await response.json();

    const container =
    document.getElementById(
        "hackathonSelector"
    );

    container.innerHTML = "";

    hackathons.forEach(hackathon => {

        container.innerHTML += `

        <div class="feature-card">

            <h3>
                ${hackathon.title}
            </h3>

            <p>
                ${hackathon.theme}
            </p>

            <button
                class="btn"
                onclick="loadProblems('${hackathon.id}')">

                View Problems

            </button>

        </div>

        `;
    });
}

async function loadProblems(
    hackathonId
){

    const response =
    await fetch(
        `/problem/problems/${hackathonId}`
    );

    const problems =
    await response.json();

    const container =
    document.getElementById(
        "problemsContainer"
    );

    container.innerHTML = "";

    if(problems.length === 0){

        container.innerHTML = `

        <div class="feature-card">

            <h3>
                No Problems Found
            </h3>

        </div>

        `;

        return;
    }

problems.forEach(problem => {

    container.innerHTML += `

    <div class="feature-card">

        <h3>
            ${problem.title}
        </h3>

        <p>
            Domain:
            ${problem.domain}
        </p>

        <p>
            Difficulty:
            ${problem.difficulty}
        </p>

        <p>
            ${problem.description}
        </p>

        <br>

        <a
        href="/submissions?hackathon_id=${hackathonId}&problem_id=${problem.id}"
        class="btn">

            Submit Solution

        </a>

    </div>

    `;
});


    showToast(
        `${problems.length} Problems Loaded`
    );
}

document.addEventListener(
    "DOMContentLoaded",
    loadHackathons
);
