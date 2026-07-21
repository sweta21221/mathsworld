const input = document.getElementById("questionInput");
const askBtn = document.getElementById("askBtn");
const chatArea = document.getElementById("chatArea");

const quickButtons = document.querySelectorAll(".quick-btn");

// Fill search box when quick question is clicked
quickButtons.forEach(button => {

    button.addEventListener("click", () => {

        input.value = button.innerText;

        input.focus();

    });

});

// Ask AI button
askBtn.addEventListener("click", askQuestion);

// Press Enter to ask
input.addEventListener("keypress", function(event){

    if(event.key === "Enter"){

        askQuestion();

    }

});

function askQuestion(){

    const question = input.value.trim();

    if(question === ""){

        alert("Please enter a maths question.");

        return;

    }

    // Student Message
    chatArea.innerHTML += `

        <div class="user-message">

            <strong>👨‍🎓 You:</strong>

            <p>${question}</p>

        </div>

    `;

    // Temporary AI Message
    chatArea.innerHTML += `

        <div class="ai-message">

            <strong>🤖 AI Tutor:</strong>

            <p>
            I am thinking about your question...
            <br><br>
            (We will connect a real AI in the next step.)
            </p>

        </div>

    `;

    input.value="";

    chatArea.scrollTop = chatArea.scrollHeight;

}