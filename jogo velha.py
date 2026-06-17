<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jogo da Velha</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

<div class="container">

    <div class="placar">
        <div>X: <span id="placarX">0</span></div>
        <div>O: <span id="placarO">0</span></div>
    </div>

    <div class="tabuleiro" id="tabuleiro">
        <div class="casa" data-index="0"></div>
        <div class="casa" data-index="1"></div>
        <div class="casa" data-index="2"></div>
        <div class="casa" data-index="3"></div>
        <div class="casa" data-index="4"></div>
        <div class="casa" data-index="5"></div>
        <div class="casa" data-index="6"></div>
        <div class="casa" data-index="7"></div>
        <div class="casa" data-index="8"></div>
    </div>

    <div class="mensagem" id="mensagem">
        Vez do jogador X
    </div>

    <button onclick="reiniciarJogo()">
        Nova Partida
    </button>

</div>

<script src="script.js"></script>

</body>
</html>*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial, Helvetica, sans-serif;
}

body{
    min-height:100vh;

    display:flex;
    justify-content:center;
    align-items:center;

    background:
    linear-gradient(
        135deg,
        #ff2ea6 0%,
        #7b2fff 35%,
        #009dff 70%,
        #ffd400 100%
    );

    overflow:hidden;
}

.container{
    width:500px;

    padding:30px;

    border-radius:35px;

    background:rgba(255,255,255,0.12);

    backdrop-filter:blur(12px);

    border:5px solid #ffffff;

    box-shadow:
    0 0 25px #ff2ea6,
    0 0 50px #009dff,
    0 0 80px rgba(255,212,0,.6);

    text-align:center;
}

.container::before{
    content:"🎮";

    position:absolute;

    font-size:60px;

    top:20px;
    left:25px;
}

.container::after{
    content:"✨";

    position:absolute;

    font-size:60px;

    top:20px;
    right:25px;
}

h1{
    color:#fff;

    font-size:48px;

    margin-bottom:20px;

    text-shadow:
    0 0 10px #ff2ea6,
    0 0 20px #009dff;
}

.placar{
    display:flex;

    justify-content:space-between;

    margin-bottom:25px;

    gap:15px;
}

.placar div{
    flex:1;

    padding:15px;

    border-radius:20px;

    color:#fff;

    font-size:28px;

    font-weight:bold;
}

.placar div:first-child{
    background:#ff2ea6;

    box-shadow:0 0 20px #ff2ea6;
}

.placar div:last-child{
    background:#009dff;

    box-shadow:0 0 20px #009dff;
}

.tabuleiro{
    display:grid;

    grid-template-columns:repeat(3,120px);

    gap:12px;

    justify-content:center;
}

.casa{
    width:120px;
    height:120px;

    border:none;

    border-radius:25px;

    background:#ffffff;

    cursor:pointer;

    display:flex;

    justify-content:center;

    align-items:center;

    transition:0.3s;
}

.casa:hover{
    transform:translateY(-5px) scale(1.05);

    background:#fff6c7;

    box-shadow:
    0 0 20px #ffd400,
    0 0 35px #ff2ea6;
}

.casa img{
    width:80px;
    height:80px;

    animation:aparecer .2s ease;
}

.mensagem{
    margin-top:25px;

    color:#fff;

    font-size:28px;

    font-weight:bold;

    text-shadow:
    0 0 15px #000;
}

button{
    margin-top:25px;

    padding:15px 35px;

    border:none;

    border-radius:20px;

    background:linear-gradient(
        90deg,
        #ff2ea6,
        #ffd400
    );

    color:#fff;

    font-size:22px;

    font-weight:bold;

    cursor:pointer;

    transition:.3s;

    box-shadow:
    0 0 20px #ff2ea6,
    0 0 30px #ffd400;
}

button:hover{
    transform:scale(1.08);

    box-shadow:
    0 0 30px #009dff,
    0 0 45px #ff2ea6;
}

@keyframes aparecer{
    from{
        transform:scale(0) rotate(-180deg);
        opacity:0;
    }

    to{
        transform:scale(1) rotate(0);
        opacity:1;
    }
}

@media(max-width:600px){

    .container{
        width:95%;
        padding:20px;
    }

    .tabuleiro{
        grid-template-columns:repeat(3,90px);
    }

    .casa{
        width:90px;
        height:90px;
    }

    .casa img{
        width:60px;
        height:60px;
    }

    h1{
        font-size:36px;
    }
}const casas = document.querySelectorAll(".casa");

const mensagem = document.getElementById("mensagem");

const placarX = document.getElementById("placarX");

const placarO = document.getElementById("placarO");

let jogador = "X";

let jogo = ["","","","","","","","",""];

let pontosX = 0;

let pontosO = 0;

const combinacoes = [
    [0,1,2],
    [3,4,5],
    [6,7,8],

    [0,3,6],
    [1,4,7],
    [2,5,8],

    [0,4,8],
    [2,4,6]
];

casas.forEach(casa=>{
    casa.addEventListener("click",jogar);
});

function jogar(){

    const indice = this.dataset.index;

    if(jogo[indice] !== "") return;

    jogo[indice] = jogador;

    if(jogador === "X"){
        this.innerHTML =
            '<img src="x.png" alt="X">';
    }else{
        this.innerHTML =
            '<img src="o.png" alt="O">';
    }

    if(verificarVitoria()){

        mensagem.innerHTML =
            `Jogador ${jogador} venceu!`;

        if(jogador==="X"){
            pontosX++;
            placarX.textContent=pontosX;
        }else{
            pontosO++;
            placarO.textContent=pontosO;
        }

        setTimeout(limparTabuleiro,1500);

        return;
    }

    if(!jogo.includes("")){

        mensagem.innerHTML =
            "Empate!";

        setTimeout(limparTabuleiro,1500);

        return;
    }

    jogador = jogador==="X" ? "O" : "X";

    mensagem.innerHTML =
        `Vez do jogador ${jogador}`;
}

function verificarVitoria(){

    return combinacoes.some(comb=>{

        return comb.every(pos=>
            jogo[pos]===jogador
        );

    });
}

function limparTabuleiro(){

    jogo = ["","","","","","","","",""];

    casas.forEach(casa=>{
        casa.innerHTML="";
    });

    jogador="X";

    mensagem.innerHTML =
        "Vez do jogador X";
}

function reiniciarJogo(){

    pontosX=0;

    pontosO=0;

    placarX.textContent=0;

    placarO.textContent=0;

    limparTabuleiro();
}