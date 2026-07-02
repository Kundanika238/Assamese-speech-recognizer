let mediaRecorder;
let audioChunks = [];

async function startRecording() {

    const stream =
        await navigator.mediaDevices.getUserMedia({
            audio: true
        });

    mediaRecorder = new MediaRecorder(stream);

    audioChunks = [];

    mediaRecorder.ondataavailable = event => {
        audioChunks.push(event.data);
    };

    mediaRecorder.start();

    document.getElementById("status").innerHTML =
        "🎤 Recording...";
}

function stopRecording() {

    mediaRecorder.stop();

    mediaRecorder.onstop = () => {

        const audioBlob =
            new Blob(audioChunks, {
                type: "audio/wav"
            });

        const file = new File(
        [audioBlob],
        "recording.webm"
        );
        const dataTransfer =
            new DataTransfer();

        dataTransfer.items.add(file);

        document.getElementById("audio")
            .files = dataTransfer.files;

        document.getElementById("status").innerHTML =
            "✅ Recording Ready";
            const audioURL =
            URL.createObjectURL(audioBlob);

            const player =
            document.getElementById("audioPlayer");

            player.src = audioURL;

            player.style.display = "block";
    };
}