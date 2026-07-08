# Task Manager em Python

Projeto de gerenciamento de tarefas desenvolvido em Python, executado no terminal.

Este projeto foi criado para praticar conceitos fundamentais de programação, como funções, listas, dicionários, estruturas condicionais, laços de repetição, validação de entrada e organização de código.

## Funcionalidades

- Adicionar tarefa
- Listar todas as tarefas
- Marcar tarefa como concluída
- Editar tarefa
- Apagar tarefa
- Listar tarefas pendentes
- Listar tarefas concluídas
- Definir prioridade da tarefa:
  - Alta
  - Média
  - Baixa

## Estrutura da tarefa

Cada tarefa é armazenada como um dicionário em Python:

```python
{
    "title": "Estudar Python",
    "description": "Revisar funções e listas",
    "priority": "A",
    "completed": False
}