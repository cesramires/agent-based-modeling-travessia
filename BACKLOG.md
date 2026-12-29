# Backlog de execução

Uma caixa marcada indica entrega verificada. O código da tarefa é estável. Os papéis E1 a E8 constam em AGENTS.md. Uma tarefa com dependência de campo pode ter a parte técnica concluída e a validação empírica registrada separadamente.

## Fundação

- [x] **T00 · Plano, perfis e caso de fronteira** · E1 e E6. Documentos de continuidade, oito perfis TOML, oito atores no YAML, exemplo de 37 carros à frente e suíte de testes locais.
- [ ] **T01 · Contrato do experimento** · E1, após T00. Criar `docs/EXPERIMENTO.md` e uma configuração de exemplo em `config/experimento.toml`. Distinguir emissão, chegada e prazo. Especificar calendário, limites de idade dos dados, quantidade de dias e precisão necessárias, margem de não inferioridade do MAE e plano de teste. Testar horários com fuso, virada de dia e alternativas inviáveis. Identificar critérios propostos sem atribuir resultados à operação.
- [ ] **T02 · Dados de entrada** · E2, após T01. Implementar contratos e leitura local de painel, contagens, viagens, canal e esperas individuais. Entregar amostras sintéticas de ambas as margens. Validar duplicatas, nulos, domínios, disponibilidade posterior ao corte e balanço da fila. Produzir relatório de qualidade por origem e sentido.
- [ ] **T03 · Coleta e observação** · E2, após T02. Documentar método permitido por fonte, importação manual e origem das observações. Implementar ingestão idempotente e registro de versões. Testar com dados locais congelados. Documentar campos que só a operadora ou uma amostra de campo podem fornecer. A coleta real e a cobertura observada devem ficar explícitas.

## Componentes independentes

- [ ] **T04 · Referências** · E7, após T02. Comparar último painel disponível, mediana de dias anteriores similares e atendimento por lotes sem reação adaptativa. Testar um dia sem histórico. Gerar distribuições de erros em validação para comparar riscos em igualdade de condições.
- [ ] **T05 · Chegadas e escolhas** · E3, após T02. Produzir entradas por margem, classe e faixa, com sementes reproduzíveis. Tratar sobredispersão e ondas. Testar a diferença entre chegadas e embarques sob saturação. Manter desvios sem dados em cenários.
- [ ] **T06 · Frota, rampas e atendimento** · E4, após T02. Implementar fases de viagem e atribuição de vagas. Testar capacidade, retorno, reforço com atraso, fila em ambas as margens e ausência de dupla contagem. Documentar a versão da grade usada.
- [ ] **T07 · Canal e clima** · E5, após T02. Separar restrição de saída, rampa e suspensão total. Testar sobreposição, retomada e evento sem fim conhecido. Tratar programação de navios como informação incerta.

## Integração e avaliação

- [ ] **T08 · Motor híbrido** · E6, após T05 a T07. Integrar S1 a S8. Reconstruir fila e frota, avançar relógio por eventos, inserir o carro de referência em cenários separados e respeitar a ordem de ações do YAML. Testar reprodução, balanço, limite de vagas, canal bloqueado, censura e horário da última vaga. Rodar inteiramente com cenários sintéticos.
- [ ] **T09 · Calibração e sensibilidade** · E6, após T03 e T08, com observações. Ajustar em desenvolvimento e avaliar sensibilidade às chegadas, capacidade e interrupções. Versionar parâmetros, sementes, identificadores de dados e cobertura. Sem dados suficientes, manter o estado de cenário.
- [ ] **T10 · Validação temporal** · E7, após T04 e T09. Congelar versões e avaliar em dias posteriores ao ajuste. Medir MAE, perda quantílica, cobertura, Brier, fração sem resposta e diferença pareada por dia. Publicar parecer por regime e horizonte. Se o modelo perder, identificar a referência vencedora.
- [ ] **T11 · Consulta e recomendação** · E8, após T08 para a interface e T10 para previsões reais. Implementar consulta local em JSON com data, hora, tolerância e prazo opcionais conforme o modo. Mostrar P50, P90, risco e alternativas viáveis. Testar falta de dados, cenários, suspensão, empate e prazo. Nunca transformar o exemplo em resultado operacional.
- [ ] **T12 · Monitoramento** · E2 e E7, após T10 e T11. Auditar atraso de fontes, erro recente e alterações de grade. Testar a retirada da recomendação quando o regime ou a qualidade invalidarem o parecer.
