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

    if (!user) {

        window.location.href =
            "/login";

        return;
    }

    const response =
        await fetch(
            `/team/get-user-teams/${user.id}`
        );

    const teams =
        await response.json();

    const container =
        document.getElementById(
            "teamsContainer"
        );

    container.innerHTML = "";

    if (teams.length === 0) {

        container.innerHTML = `

        <div class="feature-card">

            <h3>
                No Teams Found
            </h3>

            <p>
                Create your first team.
            </p>

        </div>

        `;

        return;
    }

    teams.forEach(team => {

    container.innerHTML += `

    <div class="feature-card">

        <h3>
            ${team.team_name}
        </h3>

        <p>
            Team ID:
        </p>

        <small>
            ${team.id}
        </small>

        <br><br>

        <button
            class="btn"
            onclick="openMemberModal('${team.id}')">

            Add Member

        </button>

    </div>

    `;
});
}

document
.getElementById(
    "createTeamForm"
)
.addEventListener(
    "submit",
    async function(e){

        e.preventDefault();

        const user =
            JSON.parse(
                localStorage.getItem(
                    "user"
                )
            );

        const teamName =
            document.getElementById(
                "teamName"
            ).value;
            if(!teamName.trim()){

    showToast(
        "Enter Team Name"
    );

    return;
}

        const response =
            await fetch(
                "/team/create-team",
                {
                    method:"POST",

                    headers:{
                        "Content-Type":
                        "application/json"
                    },

                    body:JSON.stringify({

                        team_name:
                        teamName,

                        leader_id:
                        user.id

                    })
                }
            );

        const data =
            await response.json();

        if(response.ok){

            showToast(
                "Team Created Successfully"
            );

            loadTeams();

            document
            .getElementById(
                "teamName"
            ).value = "";
        }

        else{

            showToast(
                data.error ||
                "Failed"
            );
        }
    }
);


document.addEventListener(
    "DOMContentLoaded",
    loadTeams
);
let selectedTeamId = null;

function openMemberModal(teamId){

    selectedTeamId =
    teamId;

    document.getElementById(
        "memberModal"
    ).style.display =
    "flex";
}

document
.getElementById(
    "addMemberBtn"
)
.addEventListener(
    "click",
    async () => {

        const memberId =
        document.getElementById(
            "memberId"
        ).value;
        if(!memberId.trim()){

    showToast(
        "Enter Member ID"
    );

    return;
}

        const response =
        await fetch(

            `/team/add-member/${selectedTeamId}`,

            {

                method:"PUT",

                headers:{
                    "Content-Type":
                    "application/json"
                },

                body:JSON.stringify({

                    user_id:
                    memberId

                })
            }
        );

        const data =
        await response.json();

        if(response.ok){

            showToast(
                "Member Added Successfully 🚀"
            );

            document.getElementById(
                "memberModal"
            ).style.display =
            "none";

            document.getElementById(
                "memberId"
            ).value = "";

            loadTeams();
        }

        else{

            showToast(
                data.error ||
                "Failed To Add Member"
            );
        }
    }
);

window.addEventListener(
    "click",
    function(event){

        const modal =
        document.getElementById(
            "memberModal"
        );

        if(event.target === modal){

            modal.style.display =
            "none";
        }
    }
);