function speak(text){

    // Stop any current speech
    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(text);

    speech.lang = "en-US";

    speech.rate = 0.85;

    speech.pitch = 1.1;

    speech.volume = 1;

    window.speechSynthesis.speak(speech);

}