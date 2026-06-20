"""
main.py

Script principal do desafio.

Fluxo do programa:
  1. Carrega as variáveis de ambiente do arquivo .env.
  2. Lê até 3 contatos cadastrados na tabela "contacts" do Supabase.
  3. Para cada contato, monta a mensagem personalizada
     "Olá, <nome_contato> tudo bem com você?" e envia via Z-API.

Como rodar:
    python main.py
"""

from dotenv import load_dotenv

from src.supabase_client import fetch_contacts
from src.zapi_client import send_whatsapp_message

# Quantidade máxima de contatos para os quais a mensagem será enviada.
# Regra do desafio: "envie para até 3 números diferentes (ou 1, se não
# tiver 3)". fetch_contacts(limit=3) já cuida disso: se a tabela tiver
# menos de 3 contatos, ele simplesmente retorna o que existir.
MAX_CONTACTS = 3


def build_message(nome_contato: str) -> str:
    """
    Monta a mensagem EXATA exigida pelo desafio, substituindo
    <nome_contato> pelo nome do contato vindo do banco de dados.

    Exemplo:
        build_message("Maria") -> "Olá, Maria tudo bem com você?"
    """
    return f"Olá, {nome_contato} tudo bem com você?"


def main():
    # Lê o arquivo .env e coloca cada chave/valor como variável de
    # ambiente do processo (os.getenv passa a enxergar essas variáveis).
    load_dotenv()

    print("🔎 Buscando contatos no Supabase...")
    contacts = fetch_contacts(limit=MAX_CONTACTS)

    if not contacts:
        print("Nenhum contato para processar. Encerrando.")
        return

    print(f"✅ {len(contacts)} contato(s) encontrado(s). Iniciando envio...\n")

    for contact in contacts:
        # .get(..., "") evita erro caso algum campo venha vazio/ausente
        nome = (contact.get("nome") or "").strip()
        telefone = (contact.get("telefone") or "").strip()

        if not nome or not telefone:
            print(f"⚠️  Contato ignorado por falta de dados: {contact}")
            continue

        mensagem = build_message(nome)

        print(f"📤 Enviando para {nome} ({telefone}): \"{mensagem}\"")
        resultado = send_whatsapp_message(telefone, mensagem)
        print(f"   ↳ Resposta da Z-API: {resultado}\n")

    print("🏁 Processo finalizado.")


# Esse "if" garante que main() só roda quando o arquivo é executado
# diretamente (python main.py), e não quando é importado por outro módulo.
if __name__ == "__main__":
    main()
