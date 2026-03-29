import getpass
import sys
import os
from database import validar_login, listar_usuarios, buscar_logs


MAX_TENTATIVAS = 3
LINHA = "─" * 50


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def cabecalho():
    print()
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║            PADARIA TIA ROSA                  ║")
    print("  ║         Sistema Administrativo               ║")
    print("  ╚══════════════════════════════════════════════╝")
    print()


def tela_login() -> dict:
    tentativas = 0

    while tentativas < MAX_TENTATIVAS:
        limpar_tela()
        cabecalho()

        if tentativas > 0:
            restantes = MAX_TENTATIVAS - tentativas
            print(f"  ⚠  Credenciais inválidas. Tentativas restantes: {restantes}\n")

        print("  Informe suas credenciais para acessar o sistema:")
        print()

        usuario = input("  Usuário : ").strip()
        try:
            senha = getpass.getpass("  Senha   : ")
        except Exception:
            senha = input("  Senha   : ")

        print()

        if not usuario or not senha:
            print("  ⚠  Usuário e senha são obrigatórios.")
            input("  [ENTER] para tentar novamente...")
            continue

        resultado = validar_login(usuario, senha)

        if resultado:
            return resultado

        tentativas += 1

    limpar_tela()
    cabecalho()
    print("   Acesso bloqueado após 3 tentativas inválidas.")
    print("  Entre em contato com o administrador do sistema.\n")
    sys.exit(1)


def menu_principal(usuario: dict):
    while True:
        limpar_tela()
        cabecalho()
        print(f"  Bem-vindo(a), {usuario['nome']}!")
        print(f"  Cargo: {usuario['cargo']}")
        print()
        print("  ┌─────────────────────────────────────────┐")
        print("  │  MENU PRINCIPAL                         │")
        print("  ├─────────────────────────────────────────┤")
        print("  │  [1] Ver usuários cadastrados           │")
        print("  │  [2] Ver log de acessos                 │")
        print("  │  [0] Sair do sistema                    │")
        print("  └─────────────────────────────────────────┘")
        print()

        opcao = input("  Digite a opção: ").strip()

        if opcao == "1":
            tela_usuarios()
        elif opcao == "2":
            tela_logs()
        elif opcao == "0":
            limpar_tela()
            cabecalho()
            print("  Sessão encerrada. Até logo!\n")
            sys.exit(0)
        else:
            print("\n    Opção inválida.")
            input("  [ENTER] para continuar...")


def tela_usuarios():
    limpar_tela()
    cabecalho()
    print("  USUÁRIOS CADASTRADOS")
    print(f"  {LINHA}")
    usuarios = listar_usuarios()
    for u in usuarios:
        status = "Ativo" if u["ativo"] else "Inativo"
        print(f"  [{u['id']}] {u['nome']} (@{u['usuario']}) — {u['cargo']} — {status}")
    print(f"  {LINHA}")
    print(f"  Total: {len(usuarios)} usuário(s)")
    input("\n  [ENTER] para voltar...")


def tela_logs():
    limpar_tela()
    cabecalho()
    print("  ÚLTIMOS 10 ACESSOS")
    print(f"  {LINHA}")
    logs = buscar_logs(10)
    if not logs:
        print("  Nenhum registro encontrado.")
    for log in logs:
        icone = "" if log["status"] == "SUCESSO" else ""
        print(f"  {icone} {log['data_hora']}  |  @{log['usuario']}  |  {log['status']}")
    print(f"  {LINHA}")
    input("\n  [ENTER] para voltar...")


if __name__ == "__main__":
    usuario_autenticado = tela_login()
    menu_principal(usuario_autenticado)
