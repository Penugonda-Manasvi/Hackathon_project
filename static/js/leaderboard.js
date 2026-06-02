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

async function loadLeaderboard(){

    const hackathonId =
    document.getElementById(
        "hackathonSelect"
    ).value;

    await fetch(
        `/leaderboard/generate-leaderboard/${hackathonId}`,
        {
            method:"POST"
        }
    );

    const response =
    await fetch(
        `/leaderboard/get-leaderboard/${hackathonId}`
    );

    const leaderboard =
    await response.json();

    const container =
    document.getElementById(
        "leaderboardContainer"
    );

    container.innerHTML = "";

    if(leaderboard.length === 0){

        container.innerHTML = `

        <div class="feature-card">

            <h3>
                No Rankings Yet
            </h3>

        </div>

        `;

        return;
    }

    container.innerHTML = `

    <table class="leaderboard-table">

        <thead>

            <tr>

                <th>Rank</th>
                <th>Team ID</th>
                <th>Problem ID</th>
                <th>Score</th>

            </tr>

        </thead>

        <tbody id="leaderboardBody">

        </tbody>

    </table>

    `;

    const body =
    document.getElementById(
        "leaderboardBody"
    );

    leaderboard.forEach(team => {

        body.innerHTML += `

        <tr>

            <td>
                ${team.rank}
            </td>

            <td>
                ${team.team_id}
            </td>

            <td>
                ${team.problem_id}
            </td>

            <td>
                ${team.score}
            </td>

        </tr>

        `;
    });

    showToast(
        "Leaderboard Updated"
    );
}

document.addEventListener(
    "DOMContentLoaded",
    loadHackathons
);