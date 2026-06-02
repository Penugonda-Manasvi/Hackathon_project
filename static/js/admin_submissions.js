async function loadSubmissions(){

    const response =
    await fetch(
        "/submission/get-all-submissions"
    );

    const submissions =
    await response.json();

    const container =
    document.getElementById(
        "submissionContainer"
    );

    container.innerHTML = "";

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
                Problem:
                ${sub.problem_title}
            </p>

            <p>
                Status:
                ${sub.status}
            </p>

            <p>
                Score:
                ${sub.score || 0}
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

document.addEventListener(
    "DOMContentLoaded",
    loadSubmissions
);