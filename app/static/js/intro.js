const buddy = localStorage.getItem("buddy");

const emoji = document.getElementById("buddyEmoji");
const name = document.getElementById("buddyName");

switch(buddy){

    case "Female Teacher":

        emoji.innerHTML="👩";

        name.innerHTML="Hello! I am Miss Lily.<br>I will teach you today!";

        break;

    case "Male Teacher":

        emoji.innerHTML="👨";

        name.innerHTML="Hello! I am Mr Alex.<br>Let's learn together!";

        break;

    case "Robot":

        emoji.innerHTML="🤖";

        name.innerHTML="Beep Beep! I am Robo.<br>Let's count together!";

        break;

    case "Panda":

        emoji.innerHTML="🐼";

        name.innerHTML="Hi! I am Pandy.<br>Let's have fun learning!";

        break;

    case "Owl":

        emoji.innerHTML="🦉";

        name.innerHTML="Hello! I am Ollie Owl.<br>Let's become smart together!";

        break;

    case "Teddy":

        emoji.innerHTML="🧸";

        name.innerHTML="Hi! I am Teddy.<br>I'm your best learning friend!";

        break;

}

function playBuddyVoice(){

    switch(buddy){

        case "Female Teacher":

            speak("Hello little superstar! I am Miss Lily. Today we are going to learn Counting Numbers.");

            break;

        case "Male Teacher":

            speak("Hello little superstar! I am Mister Alex. Let's learn counting together.");

            break;

        case "Robot":

            speak("Beep Beep! Hello! I am Robo. Welcome to the Counting Numbers adventure.");

            break;

        case "Panda":

            speak("Hi friend! I am Pandy. Let's have fun learning numbers together.");

            break;

        case "Owl":

            speak("Hello! I am Ollie Owl. Today we will become counting experts.");

            break;

        case "Teddy":

            speak("Hello! I am Teddy. I am very happy to learn counting with you.");

            break;

    }

}