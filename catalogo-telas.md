# Catálogo das telas do Prumo Hub (referência para ideias)

Descrição das telas reais do sistema, feita a partir de prints de 22/11/2026. **Os prints ficam só no computador
do Alexandre** (pasta privada) porque têm dados reais de clientes. Aqui está apenas o que cada tela faz e como é,
para inspirar posts e cenas. **Nunca publicar print real.** Nos posts e vídeos, recriar a tela com dados fictícios
(Fazenda Boa Vista, Granja Três Irmãos, Sítio Esperança, Fazenda Santa Clara, Agropecuária Sul...).

## Menu do consultor
- **Meu escritório:** Dashboard, Agenda, CRM Prumo, Central de Mensagens, Meus Clientes, Propriedades e
  Empreendimentos, Meus Contratos, Gerador de Contratos, Gerador de Orçamentos, Minha Equipe.
- **Controle financeiro:** Painel Financeiro, Transações Consolidadas, Gerador de Recibos, Gateway de Cobrança (beta),
  Notas Fiscais NF-e (em breve; não anunciar como pronto).
- **Central da propriedade:** Visão Geral, Documentos, Licenças e Projetos, Gestão do CAR, Mapa Interativo, Processos,
  Alertas de Infrações, Termômetro de Regularidade, PRAD (Recuperação de Área), Georreferenciamento.
- **Agricultura de precisão:** Mapeamentos, Monitoramento Climático, Análise de Commodities.
- **Ativos ambientais:** Créditos de Carbono, PSA, Cotas de Reserva Ambiental, Servidão Ambiental, ESG para o Agro.
- **Crédito e safra:** Gestão de Crédito Rural, Frustração de Safra.
- **Outros:** Relatórios, Configurar Notificações, Chat IA Rute, Modo Campo (em desenvolvimento; não anunciar).

## Telas
1. **Dashboard (carteira):** "Olá, [nome]! Resumo da carteira de clientes". Cinco indicadores: Total de Propriedades,
   Em Conformidade, Alerta Crítico, Em Atenção, Regularidade Média (%). Abaixo, um cartão escuro por propriedade com
   cidade/UF, selo de situação (CRÍTICA / ATENÇÃO), anel de regularidade em %, e contagem de alertas ativos,
   processos abertos, licenças em dia e documentos. Botão "IA Rute — Assistente Virtual".
2. **CRM de Clientes:** quadro de arrastar com quatro etapas coloridas: Prospect (roxo), Atividades em Andamento
   (laranja), Em Negociação (azul), Cliente (verde). Botão "Novo Lead".
3. **Licenças e Documentos Técnicos:** seletor "Modo consultor: selecione o seu cliente"; três indicadores
   Vencidas (vermelho), A Vencer (amarelo), Vigentes (verde) com barra de %; "Gerencie licenças, ARTs, laudos e
   documentos técnicos"; botões "Modelos de Checklist" e "Novo Registro".
4. **Processos (Tríplice Resp. Ambiental):** faixa "Monitoramento DOE-RS / FEPAM — verificação automática diária de
   novos processos administrativos" com botão "Verificar Agora"; abas Administrativos / Civis / Criminais; cartões
   com selos (Administrativo, Suspenso), número do auto, matéria (ex.: supressão de mata nativa), localização,
   botões Histórico e Editar.
5. **Alertas de Infrações:** abas Alertas Manuais / MapBiomas; indicadores Infrações Ativas, Críticas, Resolvidas,
   Monitoradas; registro de alertas de desmatamento, mudança de uso do solo, APP, Reserva Legal; botão "Nova Infração".
6. **Relatório de Regularidade Ambiental (Termômetro):** percentual grande de regularidade com selo (ex.: Crítico) e
   frase de situação ("Situação crítica — ação imediata necessária para evitar autos de infração"); histórico de
   conformidade; botão "Baixar PDF".
7. **Painel Financeiro:** abas Análises / Contas / Cartão de Crédito; saldo por conta; Receita, Despesas, Resultado e
   Saldo projetado dos últimos 12 meses. (Os valores reais são sigilosos; usar números fictícios.)
8. **Gestão do CAR:** "Cadastro Ambiental Rural e Regularização Ambiental"; botão "Adicionar CAR" por propriedade.
9. **Relatórios:** "Gere relatórios personalizados e exporte seus dados"; escolher fontes de dados: Propriedades,
   Licenças Ambientais, Alertas Ambientais, Documentos, Processos, Faturas; aba "Relatórios Salvos".
10. **Configurar Notificações:** "Agente PRUMO no WhatsApp" (número cadastrado consulta e envia documentos,
    orçamentos e dados dos clientes); cartões Tempo Real, Prazos Configuráveis (avisos de 1 a 120 dias antes) e
    Multicanal (push, e-mail ou WhatsApp).

## Cuidados
- Nunca mostrar nome, CPF/CNPJ, número de auto, telefone, e-mail, valor financeiro ou cidade de cliente real.
- O WhatsApp do Hub está temporariamente fora do ar (responsabilidade do dev). Até ele confirmar que voltou,
  não fazer post cuja promessa principal seja "o alerta chega no seu WhatsApp".

## Pauta de funcionalidades (ideias de post mostrando o Hub)

Criada em 09/12/2026. Ir marcando no `historico.md` o que já saiu. Dados sempre fictícios.

| Funcionalidade | Gancho possível | Pilar | Tela/módulo |
|---|---|---|---|
| Dashboard da carteira + termômetro | "Quantos clientes seus estão em risco hoje?" | Escala | indicadores, cartoes, termometro (feito 09/12) |
| Monitoramento DOE-RS/FEPAM | "O Diário Oficial publicou. Você leu?" | Risco e monitoramento | nova: faixa "verificação automática diária" + cartão de processo |
| Processos: administrativo, civil, criminal | "Um desmate, três processos diferentes" | Técnico e regulatório | nova: abas e cartões de processo |
| CRM em quadro | "Seu funil comercial cabe em 4 colunas" | Comercial e financeiro | nova: Prospect → Em andamento → Negociação → Cliente |
| Portal do Cliente | "E a licença, já saiu?" (o produtor para de ligar) | Organização e histórico | nova: visão do produtor com documentos para baixar |
| Minha Equipe com permissão por módulo | "O estagiário não precisa ver o financeiro" | Escala | nova: lista da equipe com chaves por módulo |
| Mapa: KML/KMZ, camadas APP e RL, medição | "Desenhou, mediu, sobrepôs. Sem sair do navegador" | Geotecnologia | nova: mapa com camadas ligadas |
| PRAD interativo | "PRAD que o produtor consegue acompanhar" | Técnico e regulatório | nova: fluxograma de etapas |
| Relatórios personalizados | "Relatório de 40 clientes em um clique" | Escala | nova: escolha das fontes de dados |
| Painel Financeiro | "Quanto entra no mês que vem?" | Comercial e financeiro | nova: receita, despesa e saldo projetado (fictícios) |
| Notificações com prazo configurável | "Aviso 120, 60 e 15 dias antes" (sem prometer WhatsApp) | Controle de prazos | nova: cartões de antecedência |
| Ativos: CRA, servidão, PSA, carbono | "Excedente de Reserva Legal também é receita" | Ativos ambientais | nova: cartões dos ativos da propriedade |
| Drone (GeoTIFF), clima e commodities | "O voo do drone vai direto para a fazenda certa" | Geotecnologia | nova: upload e camada no mapa |
| Crédito rural e frustração de safra | "A safra quebrou. O laudo está pronto?" | Comercial e financeiro | nova: cartão da operação de crédito |

Não anunciar como pronto: Notas Fiscais NF-e, Modo Campo, alerta por WhatsApp (enquanto estiver fora do ar).
