function showToast(message) {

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

    }, 3000);
}

async function loadTeams() {

    const user =
        JSON.parse(
            localStorage.getItem(
                "user"
            )
        );

    const response =
        await fetch(
            `/team/get-user-teams/${user.id}`
        );

    const teams =
        await response.json();

    const select =
        document.getElementById(
            "teamSelect"
        );

    select.innerHTML = "";

    teams.forEach(team => {

        select.innerHTML += `

        <option value="${team.id}">
            ${team.team_name}
        </option>

        `;
    });

    const urlParams =
        new URLSearchParams(
            window.location.search
        );

    const hackathonId =
        urlParams.get(
            "hackathon_id"
        );

    const problemId =
        urlParams.get(
            "problem_id"
        );

    
    loadSubmissions();
}

async function loadSubmissions() {
    
    const teamId =
    document.getElementById(
        "teamSelect"
    ).value;

    if(!teamId) return;

    const response =
await fetch(
    `/submission/get-all-project/${teamId}`
);

const submissions =
await response.json();

console.log("Current URL:", window.location.href);
console.log(submissions);

    const container =
document.getElementById(
    "submissionContainer"
);

container.innerHTML = "";

const submitCard =
document.querySelector(
    ".create-team-card"
);

const urlParams =
new URLSearchParams(
    window.location.search
);

const currentHackathon =
urlParams.get(
    "hackathon_id"
);

const filtered =
submissions.filter(
    sub =>
    sub.hackathon_id ===
    currentHackathon
);

if(filtered.length > 0){

    submitCard.style.display =
    "none";
}
else{

    submitCard.style.display =
    "block";
}

    filtered.forEach(sub => {

        container.innerHTML += `

        <div class="feature-card">

            <h3>
                ${sub.problem_title}
            </h3>

            <p>
                Team:
                ${sub.team_name}
            </p>

            <p>
                Status:
                ${sub.status}
            </p>

            <p>
                Score:
                ${sub.score}
            </p>

            <a
                href="${sub.github_link}"
                target="_blank">

                GitHub

            </a>

            <br><br>

            <a
                href="${sub.demo_link}"
                target="_blank">

                Demo

            </a>

            <br><br>

            <a
                href="${sub.ppt_link}"
                target="_blank">

                PPT

            </a>

        </div>

        `;
    });
}

document
    .getElementById(
        "submitBtn"
    )
    .addEventListener(
        "click",
        async () => {

            const teamId =
                document.getElementById(
                    "teamSelect"
                ).value;

            const urlParams =
new URLSearchParams(
    window.location.search
);

const hackathonId =
urlParams.get(
    "hackathon_id"
);

const problemId =
urlParams.get(
    "problem_id"
);
            const githubLink =
                document.getElementById(
                    "githubLink"
                ).value;

            const demoLink =
                document.getElementById(
                    "demoLink"
                ).value;

            const pptLink =
                document.getElementById(
                    "pptLink"
                ).value;
                if(
    !githubLink ||
    !demoLink ||
    !pptLink
){

    showToast(
        "Fill all links"
    );

    return;
}

            const response =
                await fetch(

                    `/submission/submit-project/${teamId}/${hackathonId}/${problemId}`,

                    {

                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({

                            github_link:
                                githubLink,

                            demo_link:
                                demoLink,

                            ppt_link:
                                pptLink

                        })
                    }
                );

            const data =
                await response.json();

            if (response.ok) {

                showToast(
                    "Project Submitted 🚀"
                );

                loadSubmissions();
            }

            else {

                showToast(
                    data.error ||
                    "Submission Failed"
                );
            }
        }
    );

document
    .getElementById(
        "teamSelect"
    )
    .addEventListener(
        "change",
        loadSubmissions
    );

document.addEventListener(
    "DOMContentLoaded",
    loadTeams
);
