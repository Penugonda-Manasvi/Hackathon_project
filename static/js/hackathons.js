let selectedHackathon = null;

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
        "hackathonsContainer"
    );

    container.innerHTML = "";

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
                ${hackathon.start_date}
            </p>

            <button
                class="btn"
                onclick="openRegisterModal('${hackathon.id}')">

                Register Team

            </button>

        </div>

        `;
    });
}

async function openRegisterModal(
    hackathonId
){

    selectedHackathon =
    hackathonId;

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

    document.getElementById(
        "registerModal"
    ).style.display =
    "flex";
}

document
.getElementById(
    "registerBtn"
)
.addEventListener(
    "click",
    async () => {

        const teamId =
        document.getElementById(
            "teamSelect"
        ).value;

        const idea =
        document.getElementById(
            "idea"
        ).value;

        const response =
        await fetch(

            `/registration/register/${teamId}/${selectedHackathon}`,

            {

                method:"POST",

                headers:{
                    "Content-Type":
                    "application/json"
                },

                body:JSON.stringify({

                    idea:idea

                })
            }
        );

        const data =
        await response.json();

        if(response.ok){

            showToast(
                "Registration Successful 🚀"
            );

            document.getElementById(
                "registerModal"
            ).style.display =
            "none";
        }

        else{

            showToast(
                data.error ||
                "Registration Failed"
            );
        }
    }
);

window.onclick = function(event){

    const modal =
    document.getElementById(
        "registerModal"
    );

    if(event.target === modal){

        modal.style.display =
        "none";
    }
}

document.addEventListener(
    "DOMContentLoaded",
    loadHackathons
);
