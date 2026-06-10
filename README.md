# Sistema Completo de Atendimento e Analise

Projeto completo em Python para gerenciamento de atendimentos de uma clinica
ou central de atendimento. O sistema usa estruturas de dados classicas,
persistencia em JSON, interface de terminal, relatorios em CSV e testes
unitarios basicos.

## Requisitos

- Python 3.10 ou superior
- pytest para executar os testes

## Estrutura de pastas

```text
projeto/
├── main.py
├── requirements.txt
├── README.md
├── data/
├── models/
├── structures/
├── services/
├── utils/
└── tests/
```

## Instalacao

```bash
cd projeto
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Como executar

```bash
python main.py
```

Menu disponivel:

```text
1 - Cadastrar cliente
2 - Cadastrar atendente
3 - Abrir atendimento
4 - Chamar proximo atendimento
5 - Finalizar atendimento
6 - Historico de cliente
7 - Relatorios
8 - Exportar CSV
9 - Desfazer ultima finalizacao
10 - Remover cliente inativo
11 - Listar filas
0 - Sair
```

## Exemplos de uso

1. Cadastre um cliente informando ID, nome, telefone e se possui prioridade.
2. Cadastre um atendente.
3. Abra um atendimento para o cliente.
4. Chame o proximo atendimento usando o ID do atendente.
5. Finalize o atendimento informando a duracao.
6. Gere relatorios ou exporte CSV.

Os arquivos JSON em `data/` mantem clientes, atendentes e atendimentos entre
execucoes.

## Estruturas de dados utilizadas

- Vetor ordenado: usado em `ClienteService.vetor_ordenado_por_id()` para busca
  rapida por ID.
- Vetor nao ordenado: usado em `ClienteService.vetor_temporario_nao_ordenado()`
  para armazenamento temporario.
- Fila comum: `NormalQueue`, baseada em `deque`, respeita FIFO.
- Fila de prioridade: `PriorityQueue`, tambem FIFO entre prioritarios.
- Pilha: `Stack`, usada para desfazer a ultima finalizacao.
- Lista encadeada: `LinkedList`, usada para controlar clientes ativos e remover
  clientes inativos.
- Ordenacao: Merge Sort implementado em `utils/sorting.py`.
- Recursao: contagem recursiva de atendimentos por cliente em
  `utils/recursive_utils.py`.

## Analise Big-O

- Busca binaria: O(log n), pois divide o vetor ordenado pela metade a cada
  comparacao.
- Fila comum: enqueue O(1), dequeue O(1), pois usa `collections.deque`.
- Fila de prioridade: enqueue O(1), dequeue O(1) dentro da fila prioritaria. A
  regra de negocio consulta primeiro a fila de prioridade e depois a comum.
- Pilha: push O(1), pop O(1), usando lista Python no fim do vetor.
- Lista encadeada: append O(n), busca/remocao O(n), pois pode ser necessario
  percorrer todos os nos.
- Merge Sort: O(n log n), divide recursivamente o vetor e intercala os itens.
- Vetor nao ordenado: insercao O(1) amortizado, busca O(n).

## Decisoes tecnicas

- O projeto usa orientacao a objetos para separar modelos, servicos e estruturas.
- A persistencia foi isolada em `Persistencia`, facilitando testes com diretorios
  temporarios.
- A fila de prioridade foi separada da fila comum para deixar explicita a regra:
  clientes prioritarios sempre sao chamados primeiro e, entre eles, a ordem de
  chegada e preservada.
- O atendente possui estado `ocupado`, garantindo que ele nao atenda dois
  clientes ao mesmo tempo.
- A remocao de clientes ativos usa lista encadeada e bloqueia clientes com
  atendimentos em aberto.
- Logs de cadastro, abertura, finalizacao, remocao e desfazer sao gravados em
  `logs/operacoes.log`.

## Testes

```bash
pytest
```

Os testes cobrem cadastro, validacao de ID duplicado, busca binaria, fila comum,
fila de prioridade, pilha e remocao em lista encadeada.
