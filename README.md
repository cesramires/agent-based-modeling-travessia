# Fila da balsa de Santos para Guarujá

Estudo para estimar quanto um automóvel da fila comum aguardará para embarcar ao chegar em Santos em uma data e um horário específicos. O piloto compara chegadas próximas e estima o risco de esperar mais de 30 minutos.

**Estado do projeto** · Planejamento e referência sintética testável. A previsão real depende de coleta, calibração e validação em dias posteriores. Não há coleta ativa.

## Continuar com o Codex CLI

Abra um terminal na raiz do repositório, onde estão este arquivo e a pasta oculta `.codex/agents/`. Use Python 3.11 ou superior. Os testes iniciais usam apenas a biblioteca padrão.

```bash
python -m unittest discover -s tests -v
python -m balsa.lotes
codex "Leia AGENTS.md, STATUS.md e BACKLOG.md. Implemente o primeiro item pendente com dependências satisfeitas. Use os perfis indicados, execute os testes e atualize o estado para a próxima sessão."
```

Se o comando Python do ambiente for `python3` ou `py`, use-o no lugar de `python`. Ao retomar em outra máquina, abra a cópia atualizada do Git e repita o comando do Codex. A continuidade depende dos documentos versionados. O histórico desta conversa é dispensável.

## Material de trabalho

| Arquivo | Uso |
| --- | --- |
| [Plano em Markdown](docs/PLANO.md) | Método, piloto, fontes, incerteza e critérios de decisão |
| [Plano inicial em PDF](docs/plano_balsa_santos_guaruja.pdf) | Versão para leitura e apresentação |
| [Instruções para o Codex](AGENTS.md) | Fluxo de trabalho e testes obrigatórios para alterações |
| [Backlog](BACKLOG.md) e [estado](STATUS.md) | Entregas, dependências, próximo passo e pontos em aberto |
| [Especificação dos agentes](config/agentes_balsa.yaml) | S1 a S8, E1 a E8, parâmetros, dados e contratos de saída |
| [Perfis do Codex](.codex/agents/) | Oito definições TOML para tarefas especializadas |
| [Referência por lotes](balsa/lotes.py) | Exemplo determinístico que testa a posição na fila |

## Como interpretar o exemplo

Um carro encontra 37 veículos à frente. Se em dois lotes houver 20 e 18 vagas comuns, ele entra no segundo. Com 20 e 17, aguarda o terceiro. As esperas de 14 e 24 minutos são resultados de um teste fictício.

O projeto mede o tempo desde a entrada na cauda da fila até o acesso ao convés. A navegação, o desembarque e o deslocamento até o terminal não integram esse indicador.

## Referências técnicas

- [Codex e AGENTS.md](https://developers.openai.com/codex/guides/agents-md/)
- [Agentes personalizados do Codex](https://developers.openai.com/codex/subagents/)
- [SimPy](https://simpy.readthedocs.io/en/stable/index.html) como opção para o motor futuro
