# Instruções do projeto

Trabalhe em português brasileiro. O alvo é a espera de um automóvel sem reserva em Santos, desde o fim da fila até a entrada no convés com destino ao Guarujá. Use o fuso America/Sao_Paulo. Avalie as duas margens na simulação.

## Retomada

1. Confira o estado do Git e leia STATUS.md, BACKLOG.md, docs/PLANO.md e as seções relevantes de config/agentes_balsa.yaml. Preserve alterações preexistentes.
2. Se o pedido indicar uma tarefa, priorize-a. Se for uma retomada genérica, escolha a primeira tarefa pendente que tenha dependências satisfeitas. Verifique o que já existe antes de escrever. Mantenha o plano em Markdown como versão de trabalho e o PDF como registro inicial.
3. A sessão principal integra o trabalho, testa e registra o estado. Para uma tarefa especializada, use o perfil correspondente de .codex/agents/. Delegue somente o escopo necessário. Se os perfis locais não estiverem disponíveis, leia as instruções TOML e aplique-as na sessão principal.
4. Trabalhos independentes de demanda, frota e canal podem avançar em paralelo após o contrato comum. Evite duas tarefas escrevendo o mesmo arquivo. Não inicie oito agentes para uma tarefa isolada.
5. Rode `python -m unittest discover -s tests -v` e os testes específicos. No encerramento, atualize o item em BACKLOG.md e o resumo em STATUS.md, com evidências, limitações e próximo item. Registre falhas reais e dependências externas. Avance no escopo solicitado usando exemplos sintéticos identificados quando os dados faltarem.

## Perfis de trabalho

| Código | Perfil | Responsabilidade |
| --- | --- | --- |
| E1 | balsa_coordenacao | Congelar alvo, horizontes e critérios do experimento |
| E2 | balsa_dados | Captura, origem, qualidade, contagens e amostras de espera |
| E3 | balsa_demanda | Chegadas, decisões de desvio e abandono |
| E4 | balsa_frota | Estado das balsas, capacidade efetiva, terminais e retorno |
| E5 | balsa_canal | Interrupções, canal, meteorologia e retomada |
| E6 | balsa_simulacao | Motor, calibração, experimentos e replicações |
| E7 | balsa_validacao | Auditoria temporal independente e comparação com referências |
| E8 | balsa_decisao | Boletim, risco e escolha de horário |

Os atores S1 a S8 são objetos do modelo em Python. A simulação deve ser determinística dada a sequência de entradas e as sementes. Use os perfis E1 a E8 para construir e avaliar o software.

## Regras de engenharia e de medição

- Preserve os caminhos dos dados reais fora do Git. Mantenha apenas exemplos sintéticos em tests/fixtures/. Exclua credenciais, imagens, placas e identificadores pessoais de logs e artefatos.
- Trabalhe com carimbos de evento e de disponibilidade separados. Uma revisão posterior não pode ser uma variável de entrada em uma previsão passada. Separe treino, validação e teste por dias completos.
- Registre hipóteses e evidências. Mantenha desconhecidos como nulos. Diferencie tempo publicado, espera observada e saída simulada. Regras de atendimento e vagas sem evidência só podem entrar em cenários explícitos.
- Valide conservação dos veículos, ocupação, exclusividade de posição da balsa, tempos não negativos e ausência de partidas em bloqueios. Inclua regressão para o caso do 38º veículo.
- Uma lacuna de dados pode limitar a previsão. Continue os testes de engenharia que independem desses dados. Não declare desempenho real com dados sintéticos.
- Prefira o menor conjunto de dependências necessário. Documente como instalar cada dependência nova. O fluxo inicial usa a biblioteca padrão do Python 3.11+.
- Entregue um resumo com tarefa, mudanças, evidência reproduzível e limitação. Siga a autorização do usuário para publicação, alterações remotas ou coleta recorrente.
