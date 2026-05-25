import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app) # Isso permite que o site da nuvem converse com o Python sem bloqueios de segurança

# 🔴 COLE O LINK DO SEU WEBHOOK DO DISCORD AQUI DENTRO DAS ASPAS:
URL_WEBHOOK_DISCORD = "https://discordapp.com/api/webhooks/1508594294028636211/075ElztiNO8ijKdp4CqATTJTLy_ZHuiNnp37vk1UXMK4otLQr4klLqjbB2je_5GM97hU"

@app.route('/salvar', methods=['POST'])
def salvar_dados():
    nome = request.form.get('nome_casal')
    foto = request.files.get('foto_casal')
    
    if foto and nome:
        # Prepara a mensagem de texto que vai aparecer no Discord
        dados_texto = {
            "content": f"❤️ **Novo envio do Painel do Casal!**\n**Nomes:** {nome}"
        }
        
        # Prepara o arquivo da foto em HD para o upload
        arquivos = {
            "file": (foto.filename, foto.read(), foto.content_type)
        }
        
        try:
            # Envia tudo em uma única pancada para o Discord
            resposta = requests.post(URL_WEBHOOK_DISCORD, data=dados_texto, files=arquivos)
            
            if resposta.status_code in [200, 204]:
                return jsonify({"status": "sucesso", "mensagem": "Dados enviados para o Discord!"})
            else:
                return jsonify({"status": "erro", "mensagem": "Erro ao falar com o Discord"}), 500
                
        except Exception as e:
            return jsonify({"status": "erro", "mensagem": str(e)}), 500
            
    return jsonify({"status": "erro", "mensagem": "Faltou preencher algo!"}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)