from flask import Flask
from backend import boot
import threading

app = Flask(__name__)


@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="pt">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WhatsApp Bot Manager</title>

    <style>
        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:Segoe UI,Arial,sans-serif;
        }

        body{
            background:linear-gradient(135deg,#0f172a,#1e293b);
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
        }

        .card{
            width:420px;
            background:#ffffff;
            border-radius:18px;
            padding:40px;
            text-align:center;
            box-shadow:0 20px 50px rgba(0,0,0,.25);
        }

        h1{
            color:#0f172a;
            margin-bottom:18px;
            font-size:30px;
        }

        h2{
            color:#334155;
            font-size:22px;
            margin-bottom:20px;
            font-weight:500;
        }

        p{
            color:#64748b;
            line-height:1.7;
            margin-bottom:35px;
        }

        button{
            width:100%;
            padding:16px;
            border:none;
            border-radius:12px;
            background:#2563eb;
            color:white;
            font-size:18px;
            font-weight:bold;
            cursor:pointer;
            transition:.25s;
        }

        button:hover{
            background:#1d4ed8;
        }

        footer{
            margin-top:35px;
            font-size:13px;
            color:#94a3b8;
        }
    </style>
</head>

<body>

<div class="card">

    <h1>WhatsApp Bot Manager</h1>

    <h2>Bem-vindo, Antônio Campos</h2>

    <p>
        Utilize o botão abaixo para iniciar o seu bot do WhatsApp.
    </p>

    <button onclick="startBot()">
        Iniciar Bot
    </button>

    <footer>
        Painel exclusivo de Antônio Campos
    </footer>

</div>

<script>

function startBot(){

    fetch("/start",{
        method:"POST"
    })
    .then(response=>response.text())
    .then(msg=>{
        alert(msg);
    });

}

</script>

</body>
</html>
"""


@app.route("/start", methods=["POST"])
def start():

    threading.Thread(
        target=boot,
        daemon=True
    ).start()

    return "Bot iniciado com sucesso."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)