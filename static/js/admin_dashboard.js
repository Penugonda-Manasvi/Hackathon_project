const user =
JSON.parse(
    localStorage.getItem(
        "user"
    )
);

if(
    !user ||
    user.role !== "admin"
){
    window.location.href =
    "/login";
}
function logout(){

    localStorage.removeItem(
        "token"
    );

    localStorage.removeItem(
        "user"
    );

    window.location.href =
    "/login";
}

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
async function loadDashboard(){

    const usersRes =
    await fetch(
        "/user/get-all-users"
    );

    const teamsRes =
    await fetch(
        "/team/get-all-teams"
    );

    const hacksRes =
    await fetch(
        "/hackathon/get-all-hackathon"
    );

    const users =
    await usersRes.json();

    const teams =
    await teamsRes.json();

    const hacks =
    await hacksRes.json();

    document.getElementById(
        "userCount"
    ).innerText =
    users.length;

    document.getElementById(
        "teamCount"
    ).innerText =
    teams.length;

    document.getElementById(
        "hackathonCount"
    ).innerText =
    hacks.length;

    let registrationCount = 0;

    const container =
    document.getElementById(
        "registrationContainer"
    );

    container.innerHTML = "";

    for(const hackathon of hacks){

        const regRes =
        await fetch(
            `/registration/get-all/${hackathon.id}`
        );

        const registrations =
        await regRes.json();

        registrationCount +=
        registrations.length;

        registrations.forEach(reg => {

            container.innerHTML += `

            <div class="feature-card">

                <h3>
                    ${hackathon.title}
                </h3>

                <p>
                    Team:
                    ${reg.team_id}
                </p>

                <p>
                    Idea:
                    ${reg.idea}
                </p>

                <p>
                    Status:
                    ${reg.status}
                </p>

            </div>

            `;
        });
    }

    document.getElementById(
        "registrationCount"
    ).innerText =
    registrationCount;
}

async function updateStatus(
    registrationId,
    status
){

    const response =
    await fetch(

        `/registration/update-register/${registrationId}`,

        {

            method:"PUT",

            headers:{
                "Content-Type":
                "application/json"
            },

            body:JSON.stringify({

                status:status

            })
        }
    );

    const data =
    await response.json();

    if(response.ok){

        showToast(
            `Registration ${status}`
        );

        loadDashboard();
    }

    else{

        showToast(
            data.error ||
            "Failed"
        );
    }
}

document.addEventListener(
    "DOMContentLoaded",
    loadDashboard
);