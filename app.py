from model import Lead
from stages import StageManager
from repo import LeadRepository

lead_backend = LeadRepository()
stage_manager = StageManager()

def add_lead():
    name = input("nome: ")
    company = input("empresa: ")
    email = input("email: ")

    lead = Lead(name, company, email, stage_manager.default_stage)
    modeled_lead = lead.model_leads()
    lead_backend.create_lead(modeled_lead)
    print("LEAD ADICIONADO")


def list_lead():
    leads = lead_backend.read_leads()
    if not leads:
        print("nenhuma lead")
        return

    for i, lead in enumerate(leads):
        print(f"{i:02d} | {lead['name'] :<20} | {lead['company']:>20} | {lead['email']:>20} | {lead['stage']:>20}")


def search_leads():
    user_search = input("buscar por:").strip().lower()
    if not user_search:
        print("consulta vazia")
        return

    leads = lead_backend.read_leads()
    results = []

    for i, lead in enumerate(leads):
        lead_str = f"{lead['name']} {lead['company']} {lead['email']}".lower()
        if user_search in lead_str:
            results.append(lead)
    if not results:
        print("nada!")
        return
    for i, lead in enumerate(results):
        print(f"{i:02d} | {lead['name'] :<20} | {lead['company']:>20} | {lead['email']:>20}")


def export_leads():
    path_csv = lead_backend.export_csv()
    if path_csv is None:
        print("INFEZLISMENTE N DEU")
    else:
        print(f"Leads exportados como csv para : {path_csv}")


def change_lead_stage():
    name = input("Digite o nome do lead que deseja atualizar: ").strip()
    leads = lead_backend.read_leads()
    updated_leads = stage_manager.change_stage(leads, name)
    lead_backend._save(updated_leads)


def main():
    while True:
        print_menu()
        op = input("Escolha: ")
        if op == "1":
            add_lead()
        elif op == "2":
            list_lead()
        elif op == "3":
            search_leads()
        elif op == "4":
            export_leads()
        elif op == "5":
            change_lead_stage()
        elif op == "0":
            print("ate mais")
            break
        else:
            print("invalido")


def print_menu():
    print("\n mini CRM de leads - (adicionar/listar)")
    print("[1] adicionar lead")
    print("[2] listar leads")
    print("[3] buscar lead por (nome/empresa/email):")
    print("[4] exportar leads como CSV")
    print("[5] mudar stage de um lead")
    print("[0] Sair do programa")


if __name__ == "__main__":
    main()
