const user =
    JSON.parse(
        localStorage.getItem(
            "user"
        )
    );

if (
    !user ||
    user.role !== "judge"
) {
    window.location.href =
        "/login";
}
function logout() {

    localStorage.removeItem(
        "token"
    );

    localStorage.removeItem(
        "user"
    );

    window.location.href =
        "/login";
}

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

async function loadHackathons() {

    const response =
        await fetch(
            "/hackathon/get-all-hackathon"
        );

    const hackathons =
        await response.json();

    const select =
        document.getElementById(
            "hackathonSelect"
        );

    select.innerHTML = "";

    hackathons.forEach(hackathon => {

        select.innerHTML += `

        <option value="${hackathon.id}">

            ${hackathon.title}

        </option>

        `;
    });
}

async function loadSubmissions() {

    const hackathonId =
        document.getElementById(
            "hackathonSelect"
        ).value;

    const response =
        await fetch(
            `/submission/get-all-submission/${hackathonId}`
        );

    const submissions =
        await response.json();

    const container =
        document.getElementById(
            "submissionContainer"
        );

    container.innerHTML = "";

    if (submissions.length === 0) {

        container.innerHTML = `

        <div class="feature-card">

            <h3>
                No Submissions Found
            </h3>

        </div>

        `;

        return;
    }

    submissions.forEach(sub => {

        container.innerHTML += `

        <div class="feature-card">

            <h3>
                Submission
            </h3>

            <p>
                Team:
                ${sub.team_name}
            </p>

            <p>
                Score:
                ${sub.score}
            </p>
            <p>
    Status:
    ${sub.status}
</p>

            <a
    href="${sub.github_link}"
    target="_blank">

    GitHub

</a>

<br><br>

${sub.status === "evaluated" ? `

<p>
    Already Evaluated
</p>

` : `

<input
    type="number"
    min="0"
    max="10"
    id="innovation_${sub.id}"
    placeholder="Innovation (0-10)">

<input
    type="number"
    min="0"
    max="10"
    id="technical_${sub.id}"
    placeholder="Technical (0-10)">

<input
    type="number"
    min="0"
    max="10"
    id="uiux_${sub.id}"
    placeholder="UI/UX (0-10)">

<input
    type="number"
    min="0"
    max="10"
    id="presentation_${sub.id}"
    placeholder="Presentation (0-10)">

<textarea
    id="feedback_${sub.id}"
    placeholder="Feedback">
</textarea>

<br>

<button
    class="btn"
    onclick="evaluateSubmission('${sub.id}')">

    Evaluate

</button>

`}
                

        </div>

        `;
    });
}

async function evaluateSubmission(
    submissionId
) {

    const judge =
        JSON.parse(
            localStorage.getItem(
                "user"
            )
        );
        const innovation =
parseInt(
    document.getElementById(
        `innovation_${submissionId}`
    ).value
);

const technical =
parseInt(
    document.getElementById(
        `technical_${submissionId}`
    ).value
);

const uiux =
parseInt(
    document.getElementById(
        `uiux_${submissionId}`
    ).value
);

const presentation =
parseInt(
    document.getElementById(
        `presentation_${submissionId}`
    ).value
);

if(
    isNaN(innovation) ||
    isNaN(technical) ||
    isNaN(uiux) ||
    isNaN(presentation)
){

    showToast(
        "Enter all scores"
    );

    return;
}

    const response =
        await fetch(

            `/evaluation/evaluate/${submissionId}/${judge.id}`,

            {

                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({

                    innovation_score:
                        parseInt(
                            document.getElementById(
                                `innovation_${submissionId}`
                            ).value
                        ),

                    technical_score:
                        parseInt(
                            document.getElementById(
                                `technical_${submissionId}`
                            ).value
                        ),

                    uiux_score:
                        parseInt(
                            document.getElementById(
                                `uiux_${submissionId}`
                            ).value
                        ),

                    presentation_score:
                        parseInt(
                            document.getElementById(
                                `presentation_${submissionId}`
                            ).value
                        ),

                    feedback:
                        document.getElementById(
                            `feedback_${submissionId}`
                        ).value

                })
            }
        );

    const data =
        await response.json();

    if (response.ok) {

        showToast(
            "Evaluation Submitted"
        );

        loadSubmissions();
    }

    else {

        showToast(
            data.error ||
            "Evaluation Failed"
        );
    }
}
async function loadRegistrations() {

    const hackathonId =
        document.getElementById(
            "hackathonSelect"
        ).value;

    const response =
        await fetch(
            `/registration/get-all/${hackathonId}`
        );

    const registrations =
        await response.json();

    const container =
        document.getElementById(
            "registrationContainer"
        );

    if (!container) return;

    container.innerHTML = "";

    registrations.forEach(reg => {

        container.innerHTML += `

        <div class="feature-card">

            <h3>
                Registration
            </h3>

            <p>
                Team:
                ${reg.team_name}
            </p>

            <p>
                Idea:
                ${reg.idea}
            </p>

           <p>
    Status:
    ${reg.status}
</p>

${reg.status === "pending" ? `

<button
    class="btn"
    onclick="updateRegistrationStatus(
        '${reg.id}',
        'approved'
    )">

    Approve

</button>

<br><br>

<button
    class="btn"
    onclick="updateRegistrationStatus(
        '${reg.id}',
        'rejected'
    )">

    Reject

</button>

` : `

<p>
    Decision Finalized
</p>

`}

        </div>

        `;
    });
}

async function updateRegistrationStatus(
    registrationId,
    status
) {

    const response =
        await fetch(

            `/registration/update-register/${registrationId}`,

            {

                method: "PUT",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({

                    status: status

                })
            }
        );

    const data =
        await response.json();

    if (response.ok) {

        showToast(
            `Registration ${status}`
        );

        loadRegistrations();
    }

    else {

        showToast(
            data.error ||
            "Failed"
        );
    }
}


document.addEventListener(
    "DOMContentLoaded",
    async () => {

        await loadHackathons();

        loadRegistrations();

        loadSubmissions();

        document
        .getElementById(
            "hackathonSelect"
        )
        .addEventListener(
            "change",
            () => {

                loadRegistrations();

                loadSubmissions();

            }
        );
    }
);