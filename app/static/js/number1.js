const buddy = localStorage.getItem("buddy");

const image=document.getElementById("buddyImage");

const title=document.getElementById("buddyTitle");

const speech=document.getElementById("buddySpeech");


switch(buddy){

case "Female Teacher":

image.src="/static/images/buddies/female_teacher.png";

title.innerHTML="👩 Miss Lily";

speech.innerHTML="Hello little superstar! Today we learn Number One.";

break;



case "Male Teacher":

image.src="/static/images/buddies/male_teacher.png";

title.innerHTML="👨 Mr Alex";

speech.innerHTML="Hello! Let's count together.";

break;



case "Robot":

image.src="/static/images/buddies/robot.png";

title.innerHTML="🤖 Robo";

speech.innerHTML="Beep! Welcome! Today we learn Number One.";

break;



case "Panda":

image.src="/static/images/buddies/panda.png";

title.innerHTML="🐼 Pandy";

speech.innerHTML="Hi friend! Let's count together.";

break;



case "Owl":

image.src="/static/images/buddies/owl.png";

title.innerHTML="🦉 Ollie";

speech.innerHTML="Hello! Let's become Number Champions.";

break;



case "Teddy":

image.src="/static/images/buddies/teddy.png";

title.innerHTML="🧸 Teddy";

speech.innerHTML="Hello! I'm Teddy. Let's learn together.";

break;

}