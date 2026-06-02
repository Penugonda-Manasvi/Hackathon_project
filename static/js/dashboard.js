function logout() {

    localStorage.removeItem("token");
    localStorage.removeItem("user");

    window.location.href = "/login";
}

async function loadDashboard() {

    const token = localStorage.getItem("token");

    if (!token) {

        window.location.href = "/login";
        return;
    }

    const user =
        JSON.parse(
            localStorage.getItem("user")
        );

    document.getElementById(
        "welcomeUser"
    ).innerText =
    `Welcome Back, ${user.name}`;

    const teamsRes =
        await fetch(
            `/team/get-user-teams/${user.id}`
        );

    const activeRes =
        await fetch(
            "/hackathon/active-hackathons"
        );

    const hacksRes =
        await fetch(
            "/hackathon/get-all-hackathon"
        );

    const teams =
        await teamsRes.json();

    const active =
        await activeRes.json();

    const hacks =
        await hacksRes.json();

    document.getElementById(
        "myTeamsCount"
    ).innerText =
    teams.length;

    document.getElementById(
        "activeHackathonsCount"
    ).innerText =
    active.length;

    let registrationCount = 0;
    let submissionCount = 0;

    for (const team of teams) {

        const regRes =
            await fetch(
                `/registration/get_all_register/${team.id}`
            );

        const regs =
            await regRes.json();

        registrationCount += regs.length;

        const subRes =
            await fetch(
                `/submission/get-all-project/${team.id}`
            );

        const subs =
            await subRes.json();

        submissionCount += subs.length;
    }

    document.getElementById(
        "myRegistrationsCount"
    ).innerText =
    registrationCount;

    document.getElementById(
        "mySubmissionsCount"
    ).innerText =
    submissionCount;

    const container =
        document.getElementById(
            "dashboardHackathonContainer"
        );

    container.innerHTML = "";

    hacks.forEach(hackathon => {

        container.innerHTML += `

        <div class="feature-card">

            <h3>${hackathon.title}</h3>

            <p>
                Theme:
                ${hackathon.theme}
            </p>

            <p>
                Start:
                ${hackathon.start_date}
            </p>

            <p>
                End:
                ${hackathon.end_date}
            </p>

        </div>

        `;
    });
}

document.addEventListener(
    "DOMContentLoaded",
    loadDashboard
);