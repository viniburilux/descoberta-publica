# Mapa de ativos, descobertas e capacidades

> Leitura de patrimônio do repositório `viniburilux/descoberta-publica` — dezembro de 2026.
>
> Este documento organiza o que existe, o que foi observado, o que foi reproduzido, o que permanece como hipótese e o que pode ser reutilizado. Não substitui os documentos técnicos originais nem transforma pistas em conclusões.

## 1. Tese do repositório

A **Descoberta Pública** é uma operação de transformação de informação pública dispersa em matéria-prima investigável. O ativo principal não é uma tabela isolada: é a cadeia completa **fonte → preservação → saneamento → classificação → chave territorial → cruzamento → diagnóstico de cobertura → resultado → reprodução → aplicação → pergunta seguinte**.

O repositório reúne duas linhas que se reforçam:

1. **Um acervo de dados públicos reutilizáveis**, centrado na edição PNCP de inexigibilidades e em um snapshot PNCP de terceiro mantido separadamente.
2. **Um registro integral de investigação**, com conversas, SQL, chamadas, tabelas, mapas, código, versões originais, correções, reproduções e propostas de colaboração sobre a infraestrutura da Base dos Dados.

A evolução histórica é nítida: começou como coleta e organização do PNCP; passou por higienização, categorização e ferramentas de consulta; depois incorporou reconhecimento de catálogo, cruzamentos territoriais, reconciliação de chaves, investigação geoespacial e, finalmente, um experimento explícito sobre recuperação de experiência por uma máquina.

## 2. Inventário de patrimônio

### 2.1. Escala registrada

| Camada | Ativos principais |
|---|---|
| Repositório | 1.673 arquivos versionados, 137 diretórios e 73 commits no inventário inicial |
| Dados e formatos | 914 JSON, 357 SQL, 146 CSV, 96 Markdown, 39 ZIP, TIFF, PNG, HTML/CSS, topojson, TXT, PDF e GZ |
| PNCP original | 27 pacotes por UF, 621 arquivos brutos preservados no acervo de coleta, 494.446 registros únicos na edição v0.1.2 |
| PNCP derivado | Sidecar de categorias com 494.446 linhas, resumos por UF/ano/categoria e observação municipal |
| Fonte adicional | Snapshot Kaggle separado, 3.768.885 contratações únicas, 18 modalidades e 69 Parquets por modalidade/ano |
| Investigação BD | 15 threads, 160 mensagens, 308 SQLs extraídos e 133 tabelas CSV registradas no painel de 22/11/2026 |
| Reconciliação | 4 relacionamentos catalogados, 4 configurações, 21 SQLs parametrizados, scripts de geração/relatório/catálogo/reprodução |
| Território | CSV municipal de 5.380 municípios, mapas, aplicação HTML, GeoJSON, TIFFs, timelines e evidências documentais |
| Reprodução | Geração dos 21 SQLs idêntica aos originais; regressões registradas aprovadas; reconstrução da aplicação |

### 2.2. Camadas de organização

- `dados/`: pacotes PNCP por UF, em Parquet particionado por UF e ano de publicação.
- `derivados/`: categorização v6.3, sidecars, resumos, comparação municipal 2025/2026 e validações amostrais.
- `docs/`: metodologia, fontes, dicionário de dados, limites e licenças.
- `fontes/kaggle_pncp/`: pipeline offline, manifesto, separação de fonte, hashing e mascaramento do snapshot adicional.
- `investigacoes-bd/`: acervo das investigações, conversas extraídas, SQL, resultados, pacotes, originais, reprodução e produtos.
- `bd/` e `colaboracoes/base-dos-dados/`: mapa de capacidades, demonstração e proposta de colaboração.
- `ferramentas/`: consulta DuckDB/Parquet, manifests, auditoria de duplicatas e dimensão municipal.
- `README.md`, `CHANGELOG.md`, `project.yaml`, `manifest_v012.json` e `PONTEIRO_HUB.md`: entrada, evolução e governança mínima.

## 3. Acervo PNCP: ativo de dados e de método

### 3.1. Base original de inexigibilidades

A edição v0.1.2 cobre a modalidade 9, com registros publicados entre 01/01/2025 e 06/11/2026, nas 27 UFs, com lacuna explícita de 22 a 31/08/2026. O eixo temporal é `publicacao`, não necessariamente o ano do ato. A coleta foi feita pela API pública do PNCP por UF e não foi um snapshot atômico.

O processo documentado é: 494.496 linhas brutas, remoção de 50 repetições de `numero_controle`, manutenção da atualização mais recente segundo a regra registrada, conferência dos arquivos por SHA-256 e casamento integral com a dimensão municipal por `cod_ibge` (`sem_join_ibge: 0`). Os originais privados foram preservados; a cópia pública removeu apenas a coluna interna de proveniência `url_drive_origem`.

A dimensão municipal reúne código e nome IBGE, população SIDRA 6579 (2025), PIB SIDRA 5938 (2023) e medidas de receita do Siconfi. Ela é uma camada contextual, não uma afirmação de que valor estimado seja despesa paga ou parcela do orçamento.

### 3.2. Categorização v6.3

O classificador determinístico transforma texto livre de objeto em categorias como `artistico`, `capacitacao`, `aquisicao`, `saude`, `locacao`, `consultoria`, `manutencao`, `agua`, `credenciamento`, `transporte` e `outros`, com subcategorias de artístico. O desenho importante é a ordem **coletar → categorizar → enriquecer → observar**.

A v6.3 preserva as versões anteriores e incorpora correções descobertas durante leitura dos rankings: exige contexto de festa para “São João”, remove o nome do próprio município antes de classificar e neutraliza o falso disparo de “ginástica artística”. Também registra valores que parecem ser erro de digitação de aproximadamente 1.000 vezes, excluindo-os das somas derivadas sem alterar o registro original.

A concordância de 87,8% com rótulos anteriores da Bahia é tratada corretamente como fidelidade a uma referência imperfeita, não como acurácia nacional. A validação amostral deixa visíveis melhorias semânticas, erros, empates, casos ambíguos e a cauda heterogênea de `outros`. Esse padrão — regra, amostra lida, erro conhecido, correção e histórico — é mais reutilizável que o número de concordância em si.

### 3.3. Fonte adicional Kaggle

O snapshot de Lucas Rangel S. Souza é tratado como **fonte separada**, não como soma nem substituição da edição original. O pipeline offline lê Parquet, particiona por modalidade/ano, aplica a classificação, mascara padrões de CPF/e-mail/telefone/RG, gera hashes e manifesto e registra limitações de linhagem, privacidade e validação.

O próprio acervo registra que 3.978 IDs do trusted não têm linhagem explicada pelo raw disponível, que a reaplicação do classificador não foi validada independentemente nas outras modalidades e que nomes e identificadores indiretos não são anonimizados. A capacidade aqui é a disciplina de separar fontes, não uma promessa de completude ou anonimização.

## 4. Acervo de investigação na Base dos Dados

O painel das investigações é um registro de processo, não apenas um índice de resultados. Cada frente distingue material bruto, consultas/código, resultados, reprodução, destinos possíveis e pendências.

| Frente | O que deixa como ativo | Estado do patrimônio |
|---|---|---|
| BD-001 | Garimpo PNCP de festas e eventos; casos extremos e SQL | Executado; pauta candidata, ainda exige voltar aos atos originais |
| BD-002 | Reconhecimento do catálogo e ferramentas de descoberta | Executado; base para selecionar cruzamentos |
| BD-003 | Mapa de infraestrutura e níveis documentado/inferido/desconhecido; emendas × internações | Executado; benchmark Text-to-SQL incompleto |
| BD-004 | Banco de 20 hipóteses de cruzamento | Explorado; hipóteses, não análises concluídas |
| BD-005 | Mapa de entidades em seis camadas e chaves | Explorado; pede testes sistemáticos de cobertura |
| BD-006 | Inventário territorial e normalização SICOR × CAR | Executado e reproduzido; 0% literal virou 99,999%/99,708% após normalização por período |
| BD-007 | “O Dinheiro e o Território”: crédito rural localizado pelo imóvel CAR | Executado; dataset, mapa, app e dossiê |
| BD-008 | Fechamento do cânone e decisões de rateio/recurso/snapshot | Executado; número defensável registrado |
| BD-009 | Catálogo de relacionamentos e biblioteca de diagnósticos | Executado; quarto relacionamento e novos pares são extensão natural |
| BD-010 | Micro-CARs, Rondon do Pará e Bom Sucesso; evidências geoespaciais e documentais | Investigação aprofundada com pendências explícitas; não é conclusão de irregularidade |
| BD-011 | Ciclo de experiência: recuperar → aplicar → errar → reparar → retestar | Demonstração fechada para esta família/armadilha; não generalização |
| BD-012 | Mapa técnico do MCP da BD e proposta de contribuição | Mapeado; recuperação de arquivos da sessão ainda pendente |
| Extensão SCR/PAM | SCR.data por UF, PAM municipal e cobertura SICOR × PAM | Executado parcialmente; não responde inadimplência rural municipal |
| Missão Amazônia | Diagnóstico inicial de Igarapé-Açu, varredura de catálogo e comparação paraense | Executado parcialmente; lacuna de resíduos sólidos e limites de replicabilidade explícitos |

## 5. Achados concretos e o que eles ensinam

### 5.1. Um resultado nulo pode ser resultado

O teste emendas parlamentares × internações encontrou Pearson de -0,0085. O valor não foi escondido nem convertido em narrativa forte. Isso cria um ativo de método: registrar pergunta, população, medida, resultado nulo e o que não foi testado.

### 5.2. Cobertura vem antes da interpretação

O caso SICOR × CAR mostrou o perigo de um join “óbvio”: a ligação literal apresentou 0% de cobertura; a normalização documentada do hífen recuperou 99,999% em 2019/2023 e 99,708% em 2026. O catálogo de reconciliação generaliza o procedimento para nulos, duplicidade, transformações, cobertura, resíduos e estrutura.

Outros relacionamentos registrados:

- IBAMA embargo × auto de infração: 96.293 de 96.353, ou 99,94%.
- PRODES × MapBiomas: 6.437 de 6.536, ou 98,49%.
- RAIS × CNAE: 1.035.280 de 1.036.692, ou 99,86%.

Esses números são resultados de execuções registradas, com referências de consulta e limites; não significam que todas as semânticas das tabelas estejam resolvidas.

### 5.3. O cânone do crédito rural depende de decisões explícitas

O resultado reconciliado de 2023 é **R$ 112.125.325.594,22**, em **5.380 municípios**, com recurso público e localização pelo município do imóvel rural associado no CAR. O método inclui valor em `valor_parcela_credito`, snapshot mais recente por imóvel dentro da janela, normalização de `id_car`, rateio igual entre imóveis distintos e município via área/imóvel.

O número original de funil, R$ 126,66 bilhões, não foi apagado: foi explicado como recorte diferente. O valor canônico convive com o total SICOR de R$ 406,4 bilhões e com o subtotal público classificado de R$ 121,13 bilhões; a diferença é cobertura/territorialização e filtro de recurso. Essa reconciliação é um ativo editorial e técnico.

### 5.4. A investigação territorial produz padrões espaciais, não veredictos

Os 20 imóveis outlier foram aprofundados com SICAR, IBAMA, INCRA, DOU, PRODES/DETER, SIGEF e séries de uso/cobertura. O acervo registra, entre outros pontos:

- sobreposição expressiva entre dois CARs grandes em Rondon do Pará;
- seis micro-CARs antigos retificados em dois grupos espaciais/temporais;
- microgeometrias e relações com áreas ambientais que exigem leitura documental;
- uma APP declarada fora do imóvel em um caso de São Félix do Coribe;
- histórico do PA Faz Bom Sucesso e Outras, com decreto, imissão, portaria de criação e publicação no DOU;
- PRODES e DETER consultados com controles, incluindo ausências que não equivalem a prova de ausência de evento.

O grande aprendizado é epistemológico: distância não é causa, contenção não é titularidade, espelho não é automaticamente fonte oficial, ausência numa coleção não é ausência do fato e uma classificação automática de cobertura não é desmate comprovado. As timelines preservam fatos, hipóteses, fontes, pendências e erratas — formato reutilizável para dossiês responsáveis.

### 5.5. O ciclo de experiência revelou benefício e risco

No par A/B, a experiência recuperada reduziu chamadas e transferiu estrutura e ressalvas, mas interpretou literalmente uma armadilha de snapshot: filtrou a data máxima global em vez do snapshot mais recente **por imóvel**. Isso descartou 378.322 de 489.138 imóveis ligados e produziu um resultado aproximadamente sete vezes menor.

O registro foi refinado e o teste de reparo reproduziu o número de referência ao centavo: R$ 48.292.622.454,52, 5.241 municípios e top-10 idêntico. A conclusão correta é **transferência próxima com reparo confirmado**, não “memória universal” nem aceleração geral. A seleção de experiência é lexical e programática, não semântica; o experimento mede uma família de método específica.

### 5.6. Missão Amazônia Carbono Circular

A missão em Igarapé-Açu foi executada como varredura do catálogo e diagnóstico inicial, deixando conversa, chamadas, SQLs e resultados registrados em `investigacoes-bd/conversas/extraidos/missao-amazonia/`. Ela encontrou dados suficientes para um diagnóstico inicial e comparação estadual, mas não para responder integralmente a todos os componentes do briefing.

Os resultados registrados incluem 37.925 habitantes em 2025; 9.118 domicílios permanentes no recorte de 2010, com 72,3% de abastecimento por rede geral, 65,6% de lixo coletado e 28,6% de queima do lixo; predominância de fossa rudimentar; PIB corrente de R$ 62,8 milhões em 2002 a R$ 599,3 milhões em 2023; estabelecimentos CNPJ ativos em CNAEs de coleta, recuperação e comércio de resíduos; ausência de vínculos RAIS 2024 nos códigos analisados; e concentração estadual de estabelecimentos formais em Ananindeua, Belém, Marabá, Parauapebas, Benevides, Castanhal, Santarém e Barcarena.

O catálogo consultado tinha SNIS de água e esgoto, mas não uma tabela de manejo de resíduos sólidos urbanos. Portanto, não há base nesse acervo para afirmar coleta seletiva, massa coletada, lixões, aterros ou destinação final em Igarapé-Açu. Sinais de cadastro empresarial não provam atividade operacional, fluxo entre empresas, viabilidade de replicação ou potencial de créditos de carbono. A oportunidade seguinte é transformar a varredura em uma base comparativa versionada, com despesas, contratos, empregos, empresas e ausências de cobertura marcados separadamente.

## 6. Componentes reutilizáveis

### 6.1. Pacote de procedência e integridade

- manifests SHA-256 por coleta, edição e originais;
- preservação de arquivos originais e derivados separados;
- contagens por UF/ano após transformações;
- auditoria de duplicatas em arquivo dedicado;
- distinção entre fonte primária, processamento próprio e fonte de terceiro;
- notas de licença, privacidade e escopo junto do dado.

### 6.2. Classificação textual com controle de erro

`derivados/categorizar_v63.py` é um classificador sem dependências externas, com prioridade de domínio, normalização de texto, subcategorias e detector de possível erro de escala. O componente é reutilizável para triagem, desde que acompanhado de amostra, versão, matriz de erros e aviso de que classe não é conclusão.

### 6.3. Executor configurável de reconciliação

`investigacoes-bd/originais/bd_reconciliation/source/reconcile.py` transforma JSON de relacionamento em uma suíte de SQL BigQuery Standard SQL para:

1. chaves nulas;
2. duplicidade;
3. transformações;
4. cobertura;
5. resíduos;
6. estrutura da chave, quando configurada.

Ele não executa consultas nem esconde dependência do executor. Essa separação entre geração determinística e execução externa torna o diagnóstico barato, auditável e regressável.

### 6.4. Relatório de métricas e regressão

`report.py` recomputa percentuais a partir de contagens registradas, em vez de copiar o número de destaque. `reproducao/verificar.py` gera SQL, compara bytes, executa os relatórios sobre registros e reconstrói a aplicação sem editar originais. É uma base pronta para testes de regressão de dados e métodos.

### 6.5. Catálogo de relacionamentos

As configurações JSON, exports registrados, diagnósticos e `catalog_query.py` formam uma biblioteca consultável de pares de tabelas, chaves, transformações, cobertura observada, problemas e status de validação. A unidade reutilizável não é apenas a consulta: é o relacionamento documentado.

### 6.6. Dossiê territorial multissensor

O padrão demonstrado combina:

- identificadores e atributos cadastrais;
- geometrias e interseções com Shapely/pyproj;
- camadas de embargo, cobertura, desmatamento e assentamento;
- documentos primários e cronologia;
- controles positivo/negativo;
- distinção entre fato, hipótese e pendência.

O verificador espacial e as timelines permitem adaptar o padrão a outros territórios sem transformar proximidade espacial em acusação.

### 6.7. Recuperação de experiência com avaliação explícita

`retrieve_experience.py` implementa uma versão mínima e auditável: corpus JSON, score por tokens ponderado, limiar, contexto verbatim e log. Seu valor não está em “resolver memória”, mas em oferecer uma bancada experimental para medir transferência, erro silencioso, atualização de registro e reteste.

### 6.8. Aplicações e produtos

`build_app.py`, o topojson municipal e o CSV nomeado mostram como uma investigação pode virar mapa navegável. O menu de entregas já está materializado no mapa BD: radar, base derivada, relatório, investigação, painel, serviço recorrente e ferramenta sob medida.

## 7. Capacidades demonstradas

### Engenharia e governança de dados

Coleta por API, particionamento Parquet, DuckDB, manifests, hashing, deduplicação, saneamento textual, mascaramento por padrões, preservação de originais e documentação de licenças.

### Integração e reconciliação

Diagnóstico de chave, normalização, medição de cobertura, classificação de resíduos, seleção de snapshots, rateio por entidades e reconciliação com agregados oficiais.

### Investigação territorial

Análise municipal, CAR, SICOR, PAM, MapBiomas, PRODES, DETER, IBAMA, SIGEF, INCRA e documentos oficiais, com pacotes geoespaciais e cronologias.

### Investigação assistida por máquina

Extração de conversas, inspeção de chamadas, SQL recuperável, catalogação de experiência, comparação A/B, reparo e registro de limitações.

### Comunicação e produto

Pautas, datasets, dossiês, mapas, aplicações, manuscrito/depósito e proposta de colaboração, mantendo a separação entre resultado técnico, hipótese investigável e conteúdo editorial.

## 8. Oportunidades priorizadas

A priorização abaixo combina valor demonstrado, reuso do componente existente e dependência de dados/execução ainda não resolvida.

| Prioridade | Oportunidade | Por que agora | Primeiro entregável |
|---|---|---|---|
| P0 | Empacotar o kit de reconciliação como biblioteca | Já há configs, SQLs, catálogo e reprodução; é o componente mais transversal | README operacional, schema de config e quinto relacionamento |
| P0 | Fechar o produto SICOR × CAR com atualização versionada | Existe caso completo, mapa, dataset, validação e método; falta transformar em rotina | nova execução datada, changelog de métricas e versão do dataset |
| P0 | Converter o classificador PNCP em pipeline de radar | Base, categorias, anomalias e ferramenta já existem | pipeline incremental por data, relatório de drift e revisão amostral |
| P1 | Publicar biblioteca de dossiês territoriais | O padrão micro-CARs combina geometrias, documentos e controles | template de caso com matriz fato/hipótese/fonte/pendência |
| P1 | Fazer benchmark de qualidade Text-to-SQL | BD-003 já define a pergunta e parte do material; faltam modelos/exports | gabarito, métricas, falhas e protocolo reexecutável |
| P1 | Repetir o A/B em outra família de relacionamento | O primeiro experimento é específico e pede replicação | segundo par, controle negativo e regra de atualização |
| P1 | Expandir catálogo de relacionamentos | Quatro pares formam um núcleo útil, mas não um mapa amplo | quinto relacionamento com config, export, diagnóstico e status |
| P2 | Monitorar fornecedores, sanções e contratos | O mapa de oportunidades define caso comercial claro | grafo inicial e histórico de alterações, sem inferir vínculo não provado |
| P2 | SCR.data × SICOR × PAM em escala UF/município | Há script UF e cobertura PAM; o limite de unidade está explicitado | boletim UF e estudo de compatibilidade de unidades, não inadimplência municipal |
| P2 | Missão Amazônia Carbono Circular | Diagnóstico inicial já existe; faltam série comparativa consolidada e dados de resíduos sólidos | tabela comparativa versionada, despesas, contratos, empregos e cobertura ausente |

## 9. Estado, lacunas e próximos passos

### Executado e preservado

- coleta, consolidação e publicação da edição PNCP;
- classificador v6.3, validações e documentação;
- pipeline separado do snapshot Kaggle;
- 12 frentes BD, conversas, SQLs, CSVs e pacotes;
- reconciliação de quatro relacionamentos;
- mapa municipal SICOR × CAR, app, CSV, dossiê e reprodução;
- experimento A/B com reparo;
- timelines e evidências territoriais;
- proposta de colaboração e mapa de oportunidades.

### Parcial ou pendente

- exports nativos referenciados nas conversas ainda não baixados em várias frentes;
- benchmark completo de modelos em BD-003;
- quinta relação no catálogo de reconciliação;
- nova execução independente das consultas que dependem do executor BD;
- auditoria verdadeiramente independente do caso 2022;
- recuperação dos arquivos da sessão BD-012;
- continuidade documental dos processos INCRA, demonstrativos CAR e geometrias oficiais pendentes;
- validação independente do classificador nas modalidades do snapshot Kaggle;
- consolidação da missão Amazônia em tabela comparativa versionada; o diagnóstico inicial existe, mas a frente ainda não responde integralmente ao briefing.

### Regras de interpretação que devem acompanhar qualquer reúso

- valor estimado/homologado não é valor pago;
- publicação não é necessariamente ano do ato;
- presença ou ausência numa coleção não prova presença ou ausência do fenômeno;
- classe heurística é triagem;
- cobertura de join é uma propriedade da versão, chave e transformação usadas;
- mapa/espelho não substitui fonte oficial;
- proximidade, sobreposição ou correlação não estabelecem causa, fraude, titularidade ou ilegalidade;
- fonte de terceiro mantém seus próprios termos e precisa de atribuição;
- resultado de uma execução registrada não equivale automaticamente a atualização corrente.

## 10. Leitura final: os principais aprendizados

1. **O ativo decisivo é a cadeia de evidência.** Um bom resultado é aquele que outra pessoa consegue localizar na fonte, entender na transformação e reproduzir no recorte declarado.
2. **Reconciliação é uma capacidade de produto.** Medir chave, cobertura e resíduos antes de contar uma história evita que uma junção silenciosamente errada vire narrativa.
3. **Controles negativos e falsos positivos são parte do patrimônio.** Eles mostram onde o método falha, como a classificação foi corrigida e por que uma ausência não deve ser exagerada.
4. **Território muda a pergunta.** Associar crédito ao município do imóvel, e não apenas ao município do contrato, produz uma visão nova — mas exige explicitar rateio, snapshot e cobertura.
5. **A máquina precisa de memória com verificação.** Experiência pode economizar exploração e carregar ressalvas, mas também pode induzir erro silencioso; o ciclo de reparo é tão importante quanto o primeiro acerto.
6. **Resultado editorial e capacidade comercial são dimensões diferentes.** O repositório já contém ambos: pautas e dossiês de um lado; bases derivadas, mapas, radares, relatórios e serviços recorrentes do outro.

A oportunidade maior é transformar este conjunto de experimentos em uma operação modular: **radar de dados públicos + catálogo de relações + diagnóstico de cobertura + dossiê territorial + produto navegável + registro de aprendizagem**, com cada entrega versionada e cada afirmação proporcional à evidência disponível.
