// ===============================
// Birthday Website
// ===============================

// Ambil Elemen
const lagu = document.getElementById("lagu");
const playBtn = document.getElementById("playBtn");
const pauseBtn = document.getElementById("pauseBtn");
const volume = document.getElementById("volume");
const disc = document.querySelector(".disc");
const wishButton = document.getElementById("wishButton");
const message = document.getElementById("message");

// ===============================
// PLAY MUSIC
// ===============================

playBtn.addEventListener("click", () => {

    lagu.play();

    disc.style.animationPlayState = "running";

});

// ===============================
// PAUSE MUSIC
// ===============================

pauseBtn.addEventListener("click", () => {

    lagu.pause();

    disc.style.animationPlayState = "paused";

});

// ===============================
// VOLUME
// ===============================

volume.addEventListener("input", () => {

    lagu.volume = volume.value;

});

// ===============================
// SURPRISE BUTTON
// ===============================

wishButton.addEventListener("click", () => {

    message.style.display = "block";

    createConfetti();

    createHearts();

});

// ===============================
// HEART ANIMATION
// ===============================

function createHearts(){

    for(let i=0;i<40;i++){

        const heart=document.createElement("div");

        heart.innerHTML="💖";

        heart.style.position="fixed";

        heart.style.left=Math.random()*100+"vw";

        heart.style.top="-50px";

        heart.style.fontSize=(20+Math.random()*30)+"px";

        heart.style.zIndex="9999";

        heart.style.pointerEvents="none";

        document.body.appendChild(heart);

        let y=-50;

        let x=Math.random()*window.innerWidth;

        let rotate=Math.random()*360;

        const interval=setInterval(()=>{

            y+=5;

            rotate+=3;

            heart.style.top=y+"px";

            heart.style.left=x+Math.sin(y/25)*30+"px";

            heart.style.transform=`rotate(${rotate}deg)`;

            if(y>window.innerHeight){

                clearInterval(interval);

                heart.remove();

            }

        },20);

    }

}

// ===============================
// CONFETTI
// ===============================

function createConfetti(){

    for(let i=0;i<120;i++){

        const confetti=document.createElement("div");

        confetti.style.position="fixed";

        confetti.style.width="10px";

        confetti.style.height="10px";

        confetti.style.borderRadius="50%";

        confetti.style.left=Math.random()*100+"vw";

        confetti.style.top="-20px";

        confetti.style.pointerEvents="none";

        confetti.style.zIndex="9999";

        const colors=[

            "#ff69b4",

            "#ff1493",

            "#ffb6c1",

            "#ffd700",

            "#87cefa",

            "#98fb98",

            "#ffffff"

        ];

        confetti.style.background=
            colors[Math.floor(Math.random()*colors.length)];

        document.body.appendChild(confetti);

        let y=-20;

        let rotate=0;

        const speed=2+Math.random()*5;

        const drift=Math.random()*2-1;

        const interval=setInterval(()=>{

            y+=speed;

            rotate+=8;

            confetti.style.top=y+"px";

            confetti.style.left=
                parseFloat(confetti.style.left)+drift+"px";

            confetti.style.transform=
                `rotate(${rotate}deg)`;

            if(y>window.innerHeight){

                clearInterval(interval);

                confetti.remove();

            }

        },20);

    }

}

// ===============================
// VISUALIZER RANDOM
// ===============================

const bars=document.querySelectorAll(".visualizer span");

setInterval(()=>{

    bars.forEach(bar=>{

        const tinggi=Math.floor(Math.random()*60)+10;

        bar.style.height=tinggi+"px";

    });

},180);

// ===============================
// AUTO PLAY (jika browser mengizinkan)
// ===============================

window.addEventListener("load",()=>{

    lagu.volume=1;

});

// ===============================
// JIKA LAGU SELESAI
// ===============================

lagu.addEventListener("ended",()=>{

    disc.style.animationPlayState="paused";

    alert("🎉 Selamat Ulang Tahun! Semoga semua impianmu tercapai 🎂💖");

});

// ===============================
// SPARKLE
// ===============================

setInterval(()=>{

    const star=document.createElement("div");

    star.innerHTML="✨";

    star.style.position="fixed";

    star.style.left=Math.random()*100+"vw";

    star.style.top=Math.random()*100+"vh";

    star.style.fontSize=(10+Math.random()*20)+"px";

    star.style.pointerEvents="none";

    star.style.opacity="1";

    document.body.appendChild(star);

    let opacity=1;

    const fade=setInterval(()=>{

        opacity-=0.05;

        star.style.opacity=opacity;

        if(opacity<=0){

            clearInterval(fade);

            star.remove();

        }

    },50);

},350);

// ===============================
// BALON TAMBAHAN
// ===============================

setInterval(()=>{

    const balloon=document.createElement("div");

    balloon.innerHTML="🎈";

    balloon.style.position="fixed";

    balloon.style.left=Math.random()*100+"vw";

    balloon.style.bottom="-80px";

    balloon.style.fontSize=(35+Math.random()*25)+"px";

    balloon.style.pointerEvents="none";

    balloon.style.zIndex="10";

    document.body.appendChild(balloon);

    let y=-80;

    const interval=setInterval(()=>{

        y+=3;

        balloon.style.bottom=y+"px";

        if(y>window.innerHeight+150){

            clearInterval(interval);

            balloon.remove();

        }

    },20);

},2500);