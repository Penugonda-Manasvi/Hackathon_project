let selectedHackathon = null;

const user =
JSON.parse(
    localStorage.getItem(
        "user"
    )
);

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

async function createHackathon(){

    const response = await fetch(
        "/hackathon/create-hackathon",
        {
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                title:document.getElementById("hackTitle").value,
                theme:document.getElementById("hackTheme").value,
                start_date:document.getElementById("hackStartDate").value,
                end_date:document.getElementById("hackEndDate").value
            })
        }
    );

    const data = await response.json();

    if(response.ok){

        showToast("Hackathon Created");

        loadHackathons();

    }else{

        showToast(data.error || "Failed");
    }
}

async function deleteHackathon(
hackathonId
){

const confirmed =
confirm(
    "Delete this hackathon?"
);

if(!confirmed){
    return;
}

const response =
await fetch(

    `/hackathon/delete-hackathon/${hackathonId}`,

    {
        method:"DELETE"
    }
);

const data =
await response.json();

if(response.ok){

    showToast(
        "Hackathon Deleted"
    );

    loadHackathons();

}else{

    showToast(
        data.error ||
        "Failed"
    );
}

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

    let actions = "";

    if(
        user &&
        user.role === "admin"
    ){

        actions = `

        <button
            class="btn"
            onclick="deleteHackathon('${hackathon.id}')">

            Delete

        </button>

        `;

    }else{

        actions = `

        <button
            class="btn"
            onclick="openRegisterModal('${hackathon.id}')">

            Register Team

        </button>

        `;

    }

    container.innerHTML += `

    <div class="feature-card hackathon-card">

        <h3>
            ${hackathon.title}
        </h3>

        <p>
            Theme:
            ${hackathon.theme}
        </p>

        <p>
            ${hackathon.start_date}
            →
            ${hackathon.end_date}
        </p>

        ${actions}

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
    () => {

        if(
            user &&
            user.role === "admin"
        ){
            document.getElementById(
                "createHackathonSection"
            ).style.display = "block";
        }

        loadHackathons();
    }
);
