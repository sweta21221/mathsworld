let selectedBuddy = "";

const cards = document.querySelectorAll(".buddy-card");
const startBtn = document.getElementById("startBtn");

cards.forEach(card => {

    card.addEventListener("click", () => {

        cards.forEach(c => c.classList.remove("selected"));

        card.classList.add("selected");

        selectedBuddy = card.dataset.buddy;

        const image = document.getElementById("welcomeBuddyImage");
const name = document.getElementById("welcomeBuddyName");
const message = document.getElementById("welcomeBuddyMessage");

if(selectedBuddy === "Female Teacher"){

    image.src="/static/images/buddies/female_teacher.png";
    name.innerHTML="👩 Miss Lily";
    message.innerHTML="Hello little superstar! 👋<br>I am Miss Lily. Let's learn Counting Numbers together!";

}

else if(selectedBuddy==="Male Teacher"){

    image.src="/static/images/buddies/male_teacher.png";
    name.innerHTML="👨 Mr Alex";
    message.innerHTML="Hello my little friend! 👋<br>I am Mr Alex. Let's count together!";

}

else if(selectedBuddy==="Robot"){

    image.src="/static/images/buddies/robot.png";
    name.innerHTML="🤖 Robo";
    message.innerHTML="Beep Beep! 🤖<br>Let's learn numbers together!";

}

else if(selectedBuddy==="Panda"){

    image.src="/static/images/buddies/panda.png";
    name.innerHTML="🐼 Panda";
    message.innerHTML="Hi Friend! 🐼<br>Counting is so much fun!";

}

else if(selectedBuddy==="Owl"){

    image.src="/static/images/buddies/owl.png";
    name.innerHTML="🦉 Professor Owl";
    message.innerHTML="Hello little learner! 🦉<br>I will teach you numbers today!";

}

else{

    image.src="/static/images/buddies/teddy.png";
    name.innerHTML="🧸 Teddy";
    message.innerHTML="Hello Buddy! 🧸<br>Let's play and learn counting!";

}

    });

});

startBtn.addEventListener("click", () => {

    if(selectedBuddy === ""){

        alert("Please choose your learning buddy first!");

        return;

    }

    localStorage.setItem("buddy", selectedBuddy);

    window.location.href="/kg/counting-numbers/intro";

});

const listenBtn = document.getElementById("listenWelcome");

listenBtn.addEventListener("click", () => {

    const text = document.getElementById("welcomeBuddyMessage").innerText;

    speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(text);

    speech.rate = 0.85;
    speech.pitch = 1.2;
    speech.volume = 1;

    // Try to use an English voice if available
    const voices = speechSynthesis.getVoices();
    const englishVoice = voices.find(v => v.lang.startsWith("en"));
    if (englishVoice) {
        speech.voice = englishVoice;
    }

    speechSynthesis.speak(speech);

});

// Some browsers load voices asynchronously
speechSynthesis.onvoiceschanged = () => {
    speechSynthesis.getVoices();
};
