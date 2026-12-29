# Estimar a espera de embarque em Santos

Versão inicial de 29/12/2026 · Sentido Santos → Guarujá · Fuso America/Sao_Paulo

**Pergunta do piloto** · Se um carro entrar na fila comum de Santos na data e no horário informados, qual será a distribuição de tempo até embarcar e qual a chance de esperar mais de 30 minutos?

A entrada ocorre ao alcançar a cauda da fila, inclusive fora do terminal. O fim ocorre quando o veículo acessa o convés. O carro de referência permanece até o embarque. Trânsito até a fila, navegação e desembarque podem integrar outro indicador no futuro.

## 1. O que será entregue

Para cada consulta, registrar a hora de emissão, o horário alvo e a antecedência. Calcular a mediana (P50), o tempo até o qual 90% embarcam (P90), a probabilidade de ultrapassar a tolerância e, se houver contagens adequadas, o número de veículos esperando na fila comum imediatamente antes da chegada. Comunicar a origem, a idade dos dados, os intervalos de incerteza e a condição de operação.

A tolerância de 30 minutos é uma escolha inicial, ajustável. Uma consulta às 17h para entrada às 18h compara 17h30, 17h45, 18h, 18h15 e 18h30 em cópias separadas do mesmo cenário. Comparar apenas opções viáveis e com antecedência validada.

- Para minimizar espera excessiva, ordenar pelo risco de ultrapassar a tolerância e desempatar pelo horário mediano de embarque mais cedo.
- Para um compromisso, maximizar a probabilidade de embarcar até um prazo. O menor tempo em fila pode levar a um embarque mais tardio.
- Se a incerteza da comparação for alta, comunicar empate. Durante suspensão sem retorno conhecido, divulgar a ocorrência sem estimar horário. Sem data, apresentar apenas o método ou cenários.

## 2. O que precisa ser medido

| Fonte | Informação | Como usar | Limitação |
| --- | --- | --- | --- |
| [AcquaVias, painel da linha](https://acquavias.com.br/santos-guaruja/) | Espera em Santos e no Guarujá, condições e frota da ligação | Registrar as duas margens a cada 15 minutos, quando permitido | A metodologia e a defasagem do indicador precisam de confirmação |
| [AcquaVias, primeiro mês](https://acquavias.com.br/primeiro-mes-de-operacao-da-acquavias-quase-1-milhao-de-veiculos-nas-11-travessias/) | Registro a cada 15 minutos por margem e ajuste da frota | Solicitar série e dicionário das medidas | Acesso público ao histórico completo ainda não confirmado |
| [Grade por dia e horário](https://acquavias.com.br/wp-content/uploads/2026/11/horarios-santos-guaruja.pdf) e [Hora Marcada](https://horamarcada.acquavias.com.br/) | Saídas previstas e atendimento com reserva | Versionar regras e confrontar com partidas efetivas | Às 18h de um dia útil, a grade consultada prevê até 12 minutos entre saídas por demanda. Várias balsas podem partir antes do embarque de um carro |
| [Dados Abertos SP](https://dadosabertos.sp.gov.br/dataset/volume-trav-lit) | Quantidades transportadas por categoria | Conferir totais no nível temporal disponível | Embarques limitados pela oferta não revelam todas as chegadas |
| [Autoridade Portuária de Santos](https://www.portodesantos.com.br/informacoes-operacionais/operacoes-portuarias/navegacao-e-movimento-de-navios/atracacoes-programadas/) e [ARTESP](https://www.artesp.sp.gov.br/wcm/connect/artesp_content/artesp/noticias/artesp%2Bdivulga%2Boperacao%2Bespecial%2Bpara%2Bos%2Bferiados%2Bde%2Bnatal%2Be%2Bano%2Bnovo) | Programação de navios e efeito de manobras | Cruzar versões dos avisos com interrupções observadas | Hora de atracação no porto difere do instante de passagem pela balsa |
| Observação de campo e registros autorizados | Contagens por classe, rampas, viagens e horários de entrada e embarque | Verificar a espera experimentada por quem chegou em cada faixa | Marcar quando a fila ultrapassar a área visível e controlar viés de seleção |

### Plano amostral

Cobrir dias úteis, sextas, sábados, domingos e períodos especiais. Alternar manhã, meio do dia, tarde e noite. Incluir horários tranquilos e de pico. Separar verão, feriados, paralisações e mudanças de gestão ou grade. Definir em T01 a precisão desejada e revisar o tamanho da amostra com a variação entre dias. Muitas medidas em uma única tarde não substituem vários dias independentes.

1. Para cada margem e classe, contar a fila no início e no fim de cada janela de 15 minutos, entradas, embarques e desistências. Anotar horários de cada viagem e composição de veículos. Marcar fila residual, eventual limitação de observação e tempo de rampa.
2. Para uma amostra de carros voluntários comuns, registrar apenas o par anônimo de horários e a modalidade de atendimento. Selecionar por horário de entrada e acompanhar até embarcar, mesmo que a medição atravesse a próxima janela. Se o acompanhamento acabar antes, registrar censura.
3. Preservar a hora do evento, a hora em que ficou disponível e a versão da fonte. Nunca preencher ausência com zero. Sem medição direta, a análise pode avaliar a evolução do painel, sempre identificada como tal. Não presumir API aberta.
4. Conferir por margem o balanço `Q_fim = Q_início + entradas - embarques - desistências`. Para filas por classe, contabilizar também transferências. Exemplo sintético com 40 embarques, crescimento de 25 para 35 carros e nenhuma desistência implica 50 entradas.

## 3. Modelo baseado em agentes e eventos discretos

Os agentes mantêm estado e reagem ao que podem observar. Um relógio de eventos discretos avança até a próxima mudança relevante. A linha inclui as duas margens porque o fluxo de retorno determina quando cada balsa volta a atender Santos. O canal é um recurso sujeito a restrições comuns.

| Perfil | Estado individual | Regra de decisão | Sinal de calibração |
| --- | --- | --- | --- |
| S1 · Motorista comum | Chegada, margem, posição e espaço | Entrar pela cauda e aguardar a chamada. É o perfil do carro de referência | Pares de horários de chegada e embarque |
| S2 · Motorista flexível | Horário desejado, tolerância e rota alternativa | Entrar, adiar ou desviar. Após entrar, pode desistir | Escolhas observadas e desistências, sem reaplicar desvios às entradas já medidas |
| S3 · Hora Marcada | Janela, validade e comparecimento | Apresentar-se conforme regras verificadas de reserva | Vagas utilizadas, ausências e atrasos |
| S4 · Atendimento preferencial | Classe operacional e chamada | Seguir a ordem confirmada no terminal | Contagens por classe e embarque |
| S5 · Demais usuários | Classe física, espaço e recurso | Motos, pesados autorizados, pedestres e ciclistas usam recursos compatíveis | Composição e tempo de rampa. Evitar equivalências artificiais em vagas |
| S6 · Terminal | Filas, rampas, convés e última partida | Chamar usuários, registrar acesso ao convés e despachar conforme lotação, grade e restrições | Tempo de acesso, partidas e fila residual |
| S7 · Balsa | Identificador, margem, fase e lotação | Descarregar, receber usuários, aguardar liberação, navegar e atracar no outro lado | Duração das etapas e lotação em viagens saturadas |
| S8 · Coordenação da frota | Unidades em operação e reserva, filas, avisos | Ativar ou retirar unidades com tempo de resposta observado | Escalas e registros de reforço |

Cada viagem tem uma única entidade. Modalidade de atendimento e classe física são dimensões distintas. O arquivo [agentes_balsa.yaml](../config/agentes_balsa.yaml) detalha percepção, estados, regras, eventos e parâmetros por perfil. Os [oito especialistas de execução](../AGENTS.md) desenvolvem o estudo. Eles não participam do relógio de simulação.

### Dinâmica da fila

1. **Inicialização.** Na emissão, estimar filas e posição das balsas nas duas margens. Quando o estado for incerto, simular múltiplas trajetórias anteriores compatíveis com o observado. Alongar o aquecimento até os resultados estabilizarem. Uma única leitura do painel não identifica simultaneamente fila, demanda e oferta.
2. **Chegadas.** Comparar Poisson, binomial negativa e reamostragem de blocos de dias similares. Incorporar calendário e concentração de chegadas. Apenas com observações de escolha, modelar a reação à espera divulgada e ao tempo da rota alternativa. Caso contrário, separar cenários sem pesos arbitrários.
3. **Serviço.** Medir vagas disponíveis em viagens saturadas por tipo de balsa e classe. Contar o embarque no acesso ao convés. Manobras e navegação alteram o tempo de retorno. Nunca multiplicar o número de balsas pela frequência total já observada no terminal.
4. **Canal.** Diferenciar restrição a novas partidas, bloqueio de rampa e suspensão completa. Fundir sobreposições sobre o mesmo recurso. Estimar separadamente ciclos normais e atrasos extraordinários. Não atribuir automaticamente uma parada a cada navio programado.
5. **Consulta.** Replicar o estado por alternativa, inserir um carro comum no instante alvo e registrar o primeiro embarque elegível. O carro de uma opção não afeta a outra. Testar a prioridade das ações simultâneas especificada no YAML.
6. **Incerteza.** Variar estado inicial, parâmetros, demanda, frota e interrupções. Iniciar com 1.000 trajetórias por cenário e emparelhar as fontes de aleatoriedade entre opções. Dobrar repetições até a variação do P90 ficar abaixo de 1 minuto e a do risco abaixo de 2 pontos percentuais em duas rodadas. Quando não houver convergência, informar. Esses critérios são propostas do piloto.

Para cada repetição, calcular `W = instante_de_embarque - instante_de_entrada`. Com seguimento completo, estimar `P(W > limite)` pela fração das trajetórias que excederam o limite. Estender o seguimento quando possível. Casos sem embarque observado não podem ser eliminados. Se a censura impedir identificar o P90, informar essa limitação.

## 4. Experimentos e validação

**Exemplo reproduzível** · Executar `python -m balsa.lotes`. Para o carro na posição 38, lotes de 20 e 18 vagas atendem o motorista no minuto 14. Se o segundo lote liberar 17, ele embarca no minuto 24. São valores sintéticos para testar a última vaga.

**Experimentos de sensibilidade** · Confrontar a operação de referência com uma balsa indisponível, reforço atrasado, aumento de chegadas, passagem de navio, suspensão temporária e diferentes taxas de desistência. Mudar um fator por vez e depois testar interações. Separar cenários hipotéticos de probabilidades calibradas.

**Comparação justa** · Separar blocos cronológicos de dias para treino, validação e teste. Reproduzir decisões com origem móvel usando somente o que estava disponível na emissão, incluindo versões antigas de avisos e previsões meteorológicas. Avaliar separadamente as antecedências de 15 a 120 minutos em passos de 15. Separar dias por regime de operação e reportar quantidade de veículos, dias distintos e consultas sem resposta.

- Comparar com o último painel mantido constante, a mediana histórica de faixas similares e o serviço por lotes sem decisões adaptativas. Para as referências pontuais, estimar distribuições de erros em períodos anteriores por horizonte.
- Medir erro absoluto médio da mediana em minutos, perda quantílica do P90, fração dos embarques até o P90 e Brier para espera acima de 30 minutos. A diferença de Brier é a pontuação do modelo menos a da melhor referência escolhida em validação.
- Como critério inicial para publicar o risco, exigir que o intervalo de 95% da diferença pareada por dia esteja abaixo de zero. Conferir calibração do P90 e a margem do MAE fixada em T01. Com incerteza elevada ou poucos dias, restringir o uso ao que foi validado.
- Comparar o modelo completo com uma versão sem respostas adaptativas dos motoristas e da frota. Se o comportamento adicional não melhorar a decisão, usar a referência mais adequada para previsão e reservar o modelo detalhado para explorar cenários.

## 5. Cronograma proposto e continuidade

| Período indicativo | Entrega | Especialistas |
| --- | --- | --- |
| Dias 1 a 3 | Experimento e contratos de dados | E1, E2 |
| Semanas 1 a 4 | Coleta piloto, observação e referências | E2, E7 |
| Semanas 2 a 4 | Chegadas, capacidade, canal e regimes de operação | E3, E4, E5 |
| Semanas 3 a 5 | Motor e cenários sintéticos, calibração se houver dados | E6 |
| A partir da 6ª semana | Teste em dias posteriores e boletim conforme evidências | E7, E8 |

Os períodos podem se sobrepor. O acesso aos dados e a quantidade de dias independentes condicionam a validação. Seguir o [backlog](../BACKLOG.md) e registrar continuidade em [STATUS.md](../STATUS.md).

**Referências de método** · [Protocolo ODD para descrição de modelos](https://www.jasss.org/23/2/7/S1-ODD.pdf), [SimPy para eventos discretos](https://simpy.readthedocs.io/en/stable/index.html) e [validação de séries com origem móvel](https://otexts.com/fpp3/tscv.html).
