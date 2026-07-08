import pyautogui
import webbrowser
import openpyxl
from time import sleep
from urllib.parse import quote
import logging
import re
def boot():
    """Função principal para iniciar o envio de mensagens"""
    logging.info("Iniciando o bot de envio de mensagens...")
    main()
# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('envio_mensagens.log'),
        logging.StreamHandler()
    ]
)

def validar_numero(numero):
    """Valida e limpa número de telefone"""
    if not numero:
        return None
    # Remove caracteres especiais
    numero_limpo = re.sub(r'\D', '', str(numero))
    # Verifica se tem 11 dígitos (Brasil) ou mais
    if len(numero_limpo) >= 11:
        return numero_limpo
    return None

def ler_contatos_excel(arquivo="Livro1.xlsx", pagina="Folha1"):
    """Lê contatos do arquivo Excel"""
    try:
        workbook = openpyxl.load_workbook(arquivo)
        pagina_clientes = workbook[pagina]
        
        contatos = []
        for linha in pagina_clientes.iter_rows(min_row=2):
            nome = linha[0].value
            numero = linha[1].value
            vencimento = linha[2].value if len(linha) > 2 else None
            
            # Validações
            if not nome or not numero:
                logging.warning(f"Linha incompleta ignorada: {nome}, {numero}")
                continue
            
            numero_validado = validar_numero(numero)
            if not numero_validado:
                logging.warning(f"Número inválido para {nome}: {numero}")
                continue
            
            contatos.append({
                'nome': nome,
                'numero': numero_validado,
                'vencimento': vencimento
            })
        
        logging.info(f"Total de contatos válidos: {len(contatos)}")
        return contatos
    
    except FileNotFoundError:
        logging.error(f"Arquivo não encontrado: {arquivo}")
        return []
    except Exception as e:
        logging.error(f"Erro ao ler Excel: {e}")
        return []

def criar_mensagem(nome, vencimento):
    """Cria a mensagem personalizada"""
    try:
        mensagem = (f"A paz do senhor filho/a {nome}, quero te relembrar que de segunda a sexta as 12 horas e as 00 horas, tera a live de qualidade, no nosso grupo do whatsapp. Não falte e Deus vai te abensuar rica e poderosamente."
        )
        return mensagem
    except Exception as e:
        logging.error(f"Erro ao criar mensagem para {nome}: {e}")
        return None

def enviar_mensagem_whatsapp(contato, imagem_botao="img2.png"):
    """Envia mensagem para um contato via WhatsApp"""
    try:
        nome = contato['nome']
        numero = contato['numero']
        
        logging.info(f"Enviando mensagem para {nome}...")
        
        # Criar mensagem
        mensagem = criar_mensagem(nome, contato['vencimento'])
        if not mensagem:
            logging.warning(f"Skipped {nome} - erro na criação da mensagem")
            return False
        
        # Abrir WhatsApp Web em nova aba para cada contato
        url = f"https://wa.me/{numero}?text={quote(mensagem)}"
        webbrowser.open_new_tab(url)
        logging.info(f"URL aberta: {url}")
        sleep(15)
        
        # Procurar e clicar no enter
        try:
            pyautogui.press('enter')
        except Exception as e:
            logging.warning(f"Erro ao clicar no botão para {nome}: {e}")
        
        # Fechar aba
        sleep(4)
        pyautogui.hotkey("ctrl", "w")
        sleep(3)
        
        return True
    
    except Exception as e:
        logging.error(f"Erro ao enviar para {nome}: {e}")
        return False

def main():
    """Função principal"""
    logging.info("=" * 50)
    logging.info("Iniciando envio de mensagens WhatsApp")
    logging.info("=" * 50)
    
    
    
    # Ler contatos
    contatos = ler_contatos_excel()
    
    if not contatos:
        logging.error("Nenhum contato válido para enviar")
        return
    
    # Enviar mensagens
    total = len(contatos)
    sucesso = 0
    
    for idx, contato in enumerate(contatos, 1):
        print(f"\n[{idx}/{total}] Processando {contato['nome']}...")
        
        if enviar_mensagem_whatsapp(contato):
            sucesso += 1
    
    # Resumo
    logging.info("=" * 50)
    logging.info(f"Envio concluído!")
    logging.info(f"Total: {total} | Sucesso: {sucesso} | Falhas: {total - sucesso}")
    logging.info("=" * 50)

if __name__ == "__main__":
    main()
    