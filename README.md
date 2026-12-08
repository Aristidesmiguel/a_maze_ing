# A-Maze-ing — Estrutura do Projeto

## Árvore de pastas

```
a-maze-ing/
├── a_maze_ing.py                    # só junta as peças (ponto de entrada)
├── config.txt                       # config por defeito
├── Makefile
├── README.md
├── LICENSE.md
├── pyproject.toml                   # build do pacote + config do mypy/flake8
├── .gitignore
├── mazegen-1.0.0-py3-none-any.whl   # pacote, na raiz
│
├── mazegen/                         # GENERATOR (reutilizável, independente)
│   ├── __init__.py                  # exporta MazeGenerator e MazeError
│   ├── generator.py                 # classe MazeGenerator
│   ├── algorithms.py                # DFS, Prim, Kruskal (bónus)
│   ├── pattern42.py                 # desenho e reserva do "42"
│   ├── solver.py                    # BFS do caminho mais curto
│   ├── validator.py                 # verifica as regras do labirinto
│   ├── exceptions.py                # MazeError e derivadas
│   └── README.md                    # doc curta do módulo (vai no pacote)
│
├── parsing/                         # PARSER
│   ├── __init__.py
│   ├── config_parser.py             # lê KEY=VALUE, ignora comentários
│   └── config_validator.py          # tipos, limites, entrada/saída
│
├── errors/                          # TRATAMENTO DE ERROS (da aplicação)
│   ├── __init__.py
│   ├── exceptions.py                # AppError, ConfigError, OutputError
│   └── handler.py                   # converte exceções em mensagens claras
│
├── output/                          # ESCRITA DO FICHEIRO
│   ├── __init__.py
│   └── writer.py                    # hexadecimal + entrada, saída, caminho
│
├── display/                         # VISUALIZAÇÃO E INTERAÇÃO
│   ├── __init__.py
│   ├── ascii_renderer.py            # (ou mlx_renderer.py)
│   ├── colors.py                    # paletas de cores das paredes
│   └── menu.py                      # regenerar, mostrar/esconder, cores
│
├── tests/
│   ├── test_generator.py
│   ├── test_solver.py
│   ├── test_validator.py
│   ├── test_parser.py
│   ├── test_errors.py
│   └── test_writer.py
│
└── docs/
    ├── algorithm.md                 # algoritmo escolhido e porquê
    ├── config_format.md             # formato completo do config
    ├── output_format.md             # codificação hexadecimal
    └── usage.md                     # exemplos de uso do MazeGenerator
```

## Responsabilidade de cada pacote

| Pacote | Responsabilidade |
|---|---|
| `mazegen/` | Gerador de labirintos, reutilizável e independente. Inclui o "42", o BFS e o validador. |
| `parsing/` | Lê o config (`KEY=VALUE`) e valida tipos, limites e coordenadas. |
| `errors/` | Exceções da aplicação e conversão em mensagens claras, para o programa nunca crashar. |
| `output/` | Escreve o ficheiro de saída (hexadecimal, entrada, saída e caminho mais curto). |
| `display/` | Renderização (ASCII ou MLX), cores e menu interativo. |
| `tests/` | Testes unitários (não são entregues nem avaliados). |
| `docs/` | Documentação complementar (algoritmo, formatos, exemplos de uso). |

## Regras de dependência

```
a_maze_ing.py ──► parsing ──► errors
      │           output  ──► errors
      │           display ──► errors
      └─────────► mazegen   (não importa nada do resto)
```

- `mazegen/` **não importa nenhum dos outros pacotes**, para poder ser instalado sozinho noutro projeto. Tem as suas próprias exceções.
- `errors/` **não importa nada**. Todos os outros pacotes da aplicação importam dele.
- `a_maze_ing.py` é o único que conhece tudo: chama o parser, o gerador, o writer e o display. Tem um `try-except` geral que passa qualquer exceção ao `errors/handler.py`.

## Notas práticas

- Não chames `parser` ao pacote (é o nome de um módulo antigo da biblioteca padrão). Usa `parsing`.
- No `pyproject.toml`, o pacote `.whl` inclui apenas `mazegen*`.
- O `README.md` da raiz também tem de conter a documentação curta do módulo. A pasta `docs/` é complementar.
- Exclui `build/`, `dist/`, `venv/` e `*.egg-info` do `flake8` e do `mypy`.
- Com pytest, configura `pythonpath = ["."]` no `pyproject.toml` ou adiciona `tests/__init__.py`.