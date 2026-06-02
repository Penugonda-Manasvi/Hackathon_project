async function loadStats() {

    try {

        const usersRes =
            await fetch('/user/get-all-users');

        const teamsRes =
            await fetch('/team/get-all-teams');

        const hacksRes =
            await fetch('/hackathon/get-all-hackathon');

        const activeRes =
            await fetch('/hackathon/active-hackathons');

        const users =
            await usersRes.json();

        const teams =
            await teamsRes.json();

        const hacks =
            await hacksRes.json();

        const active =
            await activeRes.json();

        const setValue = (id, value) => {

            const element =
                document.getElementById(id);

            if (element) {

                element.innerText = value;

            }

        };

        // Stats Section

        setValue(
            'userCount',
            users.length
        );

        setValue(
            'teamCount',
            teams.length
        );

        setValue(
            'hackathonCount',
            hacks.length
        );

        setValue(
            'activeHackathons',
            active.length
        );

        // Hero Dashboard

        setValue(
            'heroUsers',
            users.length
        );

        setValue(
            'heroTeams',
            teams.length
        );

        setValue(
            'heroHackathons',
            hacks.length
        );

        setValue(
            'heroActive',
            active.length
        );

        console.log("Users:", users.length);
        console.log("Teams:", teams.length);
        console.log("Hackathons:", hacks.length);
        console.log("Active:", active.length);

    }

    catch (error) {

        console.error(
            "Error loading stats:",
            error
        );

    }

}

document.addEventListener(
    'DOMContentLoaded',
    loadStats
);

async function loadHackathons() {

    try {

        const response =
        await fetch(
            '/hackathon/get-all-hackathon'
        );

        const hackathons =
        await response.json();

        const container =
        document.getElementById(
            'hackathonContainer'
        );

        if (!container) return;

        container.innerHTML = '';

        hackathons.forEach(hackathon => {

            container.innerHTML += `

                <div class="feature-card">

                    <h3>
                        ${hackathon.title}
                    </h3>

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

    catch(error){

        console.error(
            'Hackathon load error:',
            error
        );
    }
}
async function loadDashboard() {

    const token =
        localStorage.getItem("token");

    const user =
        JSON.parse(
            localStorage.getItem("user")
        );

    if (!token || !user) {

        window.location.href =
            "/login";

        return;
    }

    document.getElementById(
        "welcomeUser"
    ).innerText =
        `Welcome Back, ${user.name}`;

    try {

        const hacksRes =
            await fetch(
                "/hackathon/get-all-hackathon"
            );

        const activeRes =
            await fetch(
                "/hackathon/active-hackathons"
            );

        const hacks =
            await hacksRes.json();

        const active =
            await activeRes.json();

        document.getElementById(
            "activeHackathonsCount"
        ).innerText =
            active.length;

        const container =
            document.getElementById(
                "dashboardHackathonContainer"
            );

        container.innerHTML = "";

        hacks.forEach(hackathon => {

            container.innerHTML += `

            <div class="feature-card">

                <h3>
                    ${hackathon.title}
                </h3>

                <p>
                    ${hackathon.theme}
                </p>

                <p>
                    ${hackathon.start_date}
                    →
                    ${hackathon.end_date}
                </p>

            </div>

            `;

        });

    }

    catch(error){

        console.error(
            "Dashboard Error:",
            error
        );
    }
}
document.addEventListener(
    'DOMContentLoaded',
    () => {

        if(
            document.getElementById(
                "welcomeUser"
            )
        ){

            loadDashboard();

        }
        else{

            loadStats();

            loadHackathons();

        }

    }
);