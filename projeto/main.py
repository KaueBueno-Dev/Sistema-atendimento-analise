from datetime import datetime
from pathlib import Path

from services.atendente_service import AtendenteService
from services.atendimento_service import AtendimentoService
from services.cliente_service import ClienteService
from services.relatorio_service import RelatorioService
from utils.validators import (
    parse_yes_no,
    validate_non_empty,
    validate_positive_int,
)


DATE_FORMAT = "%Y-%m-%d"


class SistemaAtendimentoApp:
    def __init__(self) -> None:
        self.cliente_service = ClienteService()
        self.atendente_service = AtendenteService()
        self.atendimento_service = AtendimentoService(
            self.cliente_service,
            self.atendente_service,
        )

    def executar(self) -> None:
        while True:
            self._mostrar_menu()
            opcao = input("Opcao: ").strip()

            try:
                if opcao == "1":
                    self._cadastrar_cliente()
                elif opcao == "2":
                    self._cadastrar_atendente()
                elif opcao == "3":
                    self._abrir_atendimento()
                elif opcao == "4":
                    self._chamar_proximo()
                elif opcao == "5":
                    self._finalizar_atendimento()
                elif opcao == "6":
                    self._historico_cliente()
                elif opcao == "7":
                    self._relatorios()
                elif opcao == "8":
                    self._exportar_csv()
                elif opcao == "9":
                    self._desfazer_finalizacao()
                elif opcao == "10":
                    self._remover_cliente_inativo()
                elif opcao == "11":
                    self._listar_filas()
                elif opcao == "0":
                    print("Encerrando sistema.")
                    break
                else:
                    print("Opcao invalida.")
            except ValueError as error:
                print(f"Erro: {error}")

    def _cadastrar_cliente(self) -> None:
        cliente_id = validate_positive_int(input("ID do cliente: "), "ID")
        nome = validate_non_empty(input("Nome: "), "Nome")
        telefone = validate_non_empty(input("Telefone: "), "Telefone")
        prioridade = parse_yes_no(input("Prioridade? (sim/nao): "))
        cliente = self.cliente_service.cadastrar(
            cliente_id,
            nome,
            telefone,
            prioridade,
        )
        print(f"Cliente cadastrado: {cliente.nome}")

    def _cadastrar_atendente(self) -> None:
        atendente_id = validate_positive_int(input("ID do atendente: "), "ID")
        nome = validate_non_empty(input("Nome: "), "Nome")
        atendente = self.atendente_service.cadastrar(atendente_id, nome)
        print(f"Atendente cadastrado: {atendente.nome}")

    def _abrir_atendimento(self) -> None:
        cliente_id = validate_positive_int(input("ID do cliente: "), "ID")
        atendimento = self.atendimento_service.abrir_atendimento(cliente_id)
        print(f"Atendimento aberto: #{atendimento.id}")

    def _chamar_proximo(self) -> None:
        atendente_id = validate_positive_int(input("ID do atendente: "), "ID")
        atendimento = self.atendimento_service.chamar_proximo(atendente_id)
        print(
            "Atendimento chamado: "
            f"#{atendimento.id} para cliente {atendimento.cliente_id}"
        )

    def _finalizar_atendimento(self) -> None:
        atendimento_id = validate_positive_int(input("ID atendimento: "), "ID")
        duracao = validate_positive_int(
            input("Duracao em minutos: "),
            "Duracao",
        )
        atendimento = self.atendimento_service.finalizar_atendimento(
            atendimento_id,
            duracao,
        )
        print(f"Atendimento finalizado: #{atendimento.id}")

    def _historico_cliente(self) -> None:
        cliente_id = validate_positive_int(input("ID do cliente: "), "ID")
        historico = self.atendimento_service.historico_cliente(cliente_id)
        if not historico:
            print("Nenhum atendimento encontrado.")
            return
        for atendimento in historico:
            print(
                f"#{atendimento.id} | status={atendimento.status} | "
                f"duracao={atendimento.duracao_minutos or '-'} min"
            )

    def _relatorios(self) -> None:
        relatorio = RelatorioService(self.atendimento_service.atendimentos)
        print(f"Tempo medio: {relatorio.tempo_medio_atendimento():.2f} min")

        print("Top 5 clientes mais atendidos:")
        for cliente_id, total in relatorio.top_5_clientes_mais_atendidos():
            print(f"Cliente {cliente_id}: {total} atendimento(s)")

        limite = 30
        alertas = relatorio.alertas_tempo_espera(limite)
        print(f"Alertas de espera acima de {limite} min: {len(alertas)}")

        inicio_texto = input("Filtrar inicio YYYY-MM-DD (enter ignora): ").strip()
        fim_texto = input("Filtrar fim YYYY-MM-DD (enter ignora): ").strip()
        inicio = self._parse_date(inicio_texto)
        fim = self._parse_date(fim_texto)
        if inicio or fim:
            filtrados = relatorio.filtrar_por_data(inicio, fim)
            print(f"Atendimentos no filtro: {len(filtrados)}")

    def _exportar_csv(self) -> None:
        relatorio = RelatorioService(self.atendimento_service.atendimentos)
        path = Path("reports") / "atendimentos.csv"
        relatorio.exportar_csv(path)
        print(f"CSV exportado para {path}")

    def _desfazer_finalizacao(self) -> None:
        atendimento = self.atendimento_service.desfazer_ultima_finalizacao()
        print(f"Finalizacao desfeita: atendimento #{atendimento.id}")

    def _remover_cliente_inativo(self) -> None:
        cliente_id = validate_positive_int(input("ID do cliente: "), "ID")
        cliente = self.cliente_service.remover_inativo(
            cliente_id,
            self.atendimento_service.cliente_tem_atendimento_aberto(cliente_id),
        )
        print(f"Cliente inativado: {cliente.nome}")

    def _listar_filas(self) -> None:
        fila_prioridade, fila_comum = self.atendimento_service.listar_filas()
        print("Fila prioridade:")
        self._print_fila(fila_prioridade)
        print("Fila comum:")
        self._print_fila(fila_comum)

    @staticmethod
    def _print_fila(fila: list) -> None:
        if not fila:
            print("  vazia")
            return
        for atendimento in fila:
            print(f"  #{atendimento.id} cliente={atendimento.cliente_id}")

    @staticmethod
    def _parse_date(value: str) -> datetime | None:
        if not value:
            return None
        return datetime.strptime(value, DATE_FORMAT)

    @staticmethod
    def _mostrar_menu() -> None:
        print("\n=== Sistema Completo de Atendimento e Analise ===")
        print("1 - Cadastrar cliente")
        print("2 - Cadastrar atendente")
        print("3 - Abrir atendimento")
        print("4 - Chamar proximo atendimento")
        print("5 - Finalizar atendimento")
        print("6 - Historico de cliente")
        print("7 - Relatorios")
        print("8 - Exportar CSV")
        print("9 - Desfazer ultima finalizacao")
        print("10 - Remover cliente inativo")
        print("11 - Listar filas")
        print("0 - Sair")


if __name__ == "__main__":
    SistemaAtendimentoApp().executar()
