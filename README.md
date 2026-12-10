# scmi-manutencao-senai.
Projeto SENAI 

Aplicação desktop desenvolvida em Python com Tkinter e SQLite3 para cadastro e gerenciamento de equipamentos industriais.

## Requisitos

- Python 3.9 ou superior.
- Tkinter (normalmente já acompanha a instalação do Python).
- SQLite3 (incluído na biblioteca padrão do Python).

Não é necessário instalar nem configurar um servidor MySQL.

## Como executar

1. Extraia a pasta do projeto.
2. Abra o terminal dentro da pasta `SCMI`.
3. Execute:

   ```bash
   python main.py
   ```

4. O banco `database/manutencao.db` e a tabela `equipamentos` serão criados automaticamente na primeira execução.

## Estrutura

- `conexao.py`: conexão SQLite e criação da tabela.
- `modelo.py`: entidade Equipamento e validações.
- `dao.py`: operações de persistência (CRUD).
- `interface.py`: telas, eventos e mensagens Tkinter.
- `main.py`: inicialização do sistema.
- `database/manutencao.db`: banco de dados criado automaticamente.

## Estrutura da tabela

| Campo | Tipo | Regra |
|---|---|---|
| id | INTEGER | Chave primária com autoincremento |
| codigo_patrimonio | TEXT | Obrigatório e único |
| nome | TEXT | Obrigatório |
| setor | TEXT | Obrigatório |
| status | TEXT | Operacional, Em Manutenção ou Inativo |

## Exceções e validações

- `ValueError`: campos obrigatórios vazios, status inválido, código fora do padrão ou código duplicado.
- `EquipamentoNaoEncontradoError`: busca ou operação de atualização/exclusão sem registro correspondente.
- `ErroConexaoDB`: falha ao abrir o banco ou criar a tabela.
- `sqlite3.Error` e subclasses: erros de integridade e de execução do banco, tratados na camada DAO.
- A interface apresenta os erros por `messagebox`, em vez de depender apenas do terminal.
- Conexões e cursores são fechados em blocos `finally`.

## Como testar

1. Cadastre um equipamento com código `MAQ-001`.
2. Tente cadastrar novamente `MAQ-001`: o sistema deve avisar que o código já existe.
3. Tente salvar com nome ou setor vazio: a validação deve impedir o cadastro.
4. Selecione um item na tabela, altere os dados e clique em **Atualizar**.
5. Selecione um item e clique em **Excluir**: o sistema solicitará confirmação.
6. Pesquise parte de um código ou nome de setor.
7. Feche e abra novamente o programa: os registros devem continuar salvos no arquivo SQLite.

## Observação sobre SQLite

O enunciado original solicita MySQL. Esta versão substitui essa tecnologia por SQLite3, conforme solicitado. Por isso, os parâmetros das consultas são `?` em vez de `%s`, e não existe serviço de banco de dados para desligar ou credenciais de servidor para testar. O arquivo do banco é local.
