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
async function createProblem(){

    const hackathonId =
    document.getElementById(
        "hackathonSelect"
    ).value;

    const response =
    await fetch(

        `/problem/add-problem/${hackathonId}`,

        {

            method:"POST",

            headers:{
                "Content-Type":
                "application/json"
            },

            body:JSON.stringify({

                title:
                document.getElementById(
                    "problemTitle"
                ).value,

                domain:
                document.getElementById(
                    "problemDomain"
                ).value,

                difficulty:
                document.getElementById(
                    "problemDifficulty"
                ).value,

                description:
                document.getElementById(
                    "problemDescription"
                ).value

            })
        }
    );

    const data =
    await response.json();

    if(response.ok){

        showToast(
            "Problem Added"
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
    if(
    user &&
    user.role === "admin"
){

    document.getElementById(
        "createProblemSection"
    ).style.display = "block";

    const select =
    document.getElementById(
        "hackathonSelect"
    );

    select.innerHTML = "";

    hackathons.forEach(h => {

        select.innerHTML += `

        <option value="${h.id}">
            ${h.title}
        </option>

        `;
    });
}

    const container =
    document.getElementById(
        "hackathonSelector"
    );

    container.innerHTML = "";

    hackathons.forEach(hackathon => {

        container.innerHTML += `

        <div class="feature-card">

            <h3>
                ${hackathon.title}
            </h3>

            <p>
                ${hackathon.theme}
            </p>

            <button
                class="btn"
                onclick="loadProblems('${hackathon.id}')">

                View Problems

            </button>

        </div>

        `;
    });
}

async function loadProblems(
    hackathonId
){

    const response =
    await fetch(
        `/problem/problems/${hackathonId}`
    );

    const problems =
    await response.json();

    const container =
    document.getElementById(
        "problemsContainer"
    );

    container.innerHTML = "";

    if(problems.length === 0){

        container.innerHTML = `

        <div class="feature-card">

            <h3>
                No Problems Found
            </h3>

        </div>

        `;

        return;
    }

problems.forEach(problem => {

    let actions = "";

    if(
        user &&
        user.role === "admin"
    ){

        actions = `

        <button
            class="btn"
            onclick="deleteProblem(
                '${hackathonId}',
                '${problem.id}'
            )">

            Delete Problem

        </button>

        `;

    }else{

        actions = `

        <a
            href="/submissions?hackathon_id=${hackathonId}&problem_id=${problem.id}"
            class="btn">

            Submit Solution

        </a>

        `;
    }

    container.innerHTML += `

    <div class="feature-card">

        <h3>
            ${problem.title}
        </h3>

        <p>
            Domain:
            ${problem.domain}
        </p>

        <p>
            Difficulty:
            ${problem.difficulty}
        </p>

        <p>
            ${problem.description}
        </p>

        ${actions}

    </div>

    `;
});


    showToast(
        `${problems.length} Problems Loaded`
    );
}
async function deleteProblem(
    hackathonId,
    problemId
){

    const response =
    await fetch(

        `/problem/delete-problem/${hackathonId}/${problemId}`,

        {
            method:"DELETE"
        }
    );

    const data =
    await response.json();

    if(response.ok){

        showToast(
            "Problem Deleted"
        );

        loadProblems(
            hackathonId
        );

    }else{

        showToast(
            data.error ||
            "Delete Failed"
        );
    }
}
document.addEventListener(
    "DOMContentLoaded",
    () => {

        const dashboardLink =
        document.getElementById(
            "dashboardLink"
        );

        if(
            user &&
            user.role === "admin"
        ){
            dashboardLink.href =
            "/admin";
        }
        else{
            dashboardLink.href =
            "/dashboard";
        }

        loadHackathons();
    }
);
