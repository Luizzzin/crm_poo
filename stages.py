class StageManager:
    def __init__(self):
        self.stages = [
            "novo",
            "contatado",
            "visita agendada",
            "proposta feita",
            "vendido ou alugado"]
        self.default_stage = self.stages[0]
    def list_stages(self):
        print("ESTAGIOS DISPONIVEIS")
        for i, stage in enumerate(self.stages, start=1):
            print(f"[{i}]{stage}")
    def buscar_pelo_index(self, index):
        if 1 <= index <= len(self.stages):
            return self.stages[index - 1]
        return None
    def change_stage(self, leads, lead_name):
        
        achado = False
        for lead in leads:
            if lead["name"].lower() == lead_name.lower():
                achado = True
                print(f"\nLead encontrado: {lead['name']}")
                print(f"Stage atual: {lead['stage']}")
                self.list_stages()

                try:
                    escolha = int(input("\nEscolha o novo stage (número): "))
                    novo_stage = self.buscar_pelo_index(escolha)
                    if novo_stage:
                        lead["stage"] = novo_stage
                        print(f"Stage atualizado para: {novo_stage}")
                    else:
                        print("Opção inválida.")
                except ValueError:
                    print("Entrada inválida. Use um número.")
                break

        if not achado:
            print("Lead não encontrado.")
        return leads