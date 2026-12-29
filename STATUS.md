# Estado de execução

Atualizado em 29/12/2026.

**Próxima tarefa** · T01, definir o experimento e os critérios de decisão. Em seguida, T02 pode ser desenvolvido com dados sintéticos mesmo sem o acesso ao histórico.

## Evidências disponíveis

- O plano, as fontes consultadas, os perfis dos oito especialistas e as regras dos oito atores integram o repositório.
- A referência determinística cobre a vaga limítrofe, fila vazia, embarque imediato, falta de acompanhamento e entradas inválidas.
- A verificação inicial passou nos 8 testes. O comando `python -m unittest discover -s tests -v` verifica o exemplo, os oito perfis TOML e os documentos de continuidade. O comando `python -m balsa.lotes` reproduz os dois cenários sintéticos do plano.
- Ainda faltam coleta, calibração, simulação completa e validação externa. Nenhum horário real está classificado.

## Decisões iniciais revisáveis

Veículo de referência comum sem reserva, permanência até o embarque, tolerância de 30 min e antecedência de 15 a 120 min. O objetivo padrão é reduzir o risco de ultrapassar o limite. Se houver prazo específico, priorizar embarque no prazo.

## Pontos em aberto

- Acesso a séries históricas completas por margem, horário efetivo de atualização e definição exata do indicador do painel.
- Filas, chegadas, desistências, tempos individuais e composição por viagem. Sem observação independente, a validação do tempo do motorista fica pendente.
- Regra local de vagas e atendimento, posição inicial das balsas e duração real das restrições no canal.
- Os dias do piloto devem representar os regimes que se pretende divulgar. Não extrapolar uma amostra de verão para o ano todo.

Na próxima atualização, trocar a primeira linha de ação e registrar testes executados, resultados, hipóteses novas e dependências que permanecerem abertas.
