const messages =
document.getElementById(
"messages"
);

const input =
document.getElementById(
"message"
);

input.addEventListener(
"keypress",
function(e){

    if(
        e.key === "Enter"
    ){

        sendMessage();
    }
}

);

async function sendMessage(){

const message =
input.value.trim();

if(!message){
    return;
}

messages.innerHTML += `
    <div class="user">
        ${message}
    </div>
`;

input.value = "";

messages.scrollTop =
messages.scrollHeight;

const typingId =
"typing-" +
Date.now();

messages.innerHTML += `
    <div
        class="bot"
        id="${typingId}"
    >
        ⏳ Thinking...
    </div>
`;

try{

    const response =
    await fetch(
        "http://127.0.0.1:8000/chat",
        {
            method:"POST",

            headers:{
                "Content-Type":
                "application/json"
            },

            body:JSON.stringify({
                message:message
            })
        }
    );

    const data =
    await response.json();

    document
    .getElementById(
        typingId
    )
    .remove();

    messages.innerHTML += `
        <div class="bot">
            ${data.answer}
        </div>
    `;

    messages.scrollTop =
    messages.scrollHeight;
}

catch(error){

    document
    .getElementById(
        typingId
    )
    .remove();

    messages.innerHTML += `
        <div class="bot">
            ❌ Server Offline
        </div>
    `;
}

}
