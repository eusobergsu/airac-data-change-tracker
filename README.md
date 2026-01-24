# AIRAC-Data-Change-Tracker

## Visão Geral

O **AIRAC Data Change Tracker** é uma ferramenta de apoio à gestão de dados aeronáuticos, projetada para **detectar, classificar e documentar mudanças entre ciclos AIRAC** de forma auditável e reproduzível.

O projeto nasce de uma dor real do setor aeronáutico: a cada 28 dias, autoridades publicam centenas ou milhares de alterações em dados críticos (aeródromos, fixos, espaços aéreos). A revisão puramente manual não escala, é suscetível a erro e consome tempo operacional valioso.

Este sistema **não substitui o julgamento humano nem autoridades aeronáuticas**. Ele **amplifica a capacidade analítica de equipes de dados aeronáuticos**, oferecendo rastreabilidade, padronização e apoio à decisão.

---

## Objetivos do Projeto

* Comparar dois ciclos AIRAC (AIRAC N e AIRAC N-1)
* Detectar automaticamente mudanças relevantes
* Classificar o tipo de alteração (adição, remoção, modificação)
* Sugerir impacto operacional com base em regras aeronáuticas
* Gerar relatórios claros, auditáveis e versionáveis

✅ É uma **ferramenta de apoio à gestão de dados aeronáuticos**

---

## Conceito-chave: AIRAC

**AIRAC (Aeronautical Information Regulation And Control)** é o sistema internacional que regula a publicação de informações aeronáuticas.

* Ciclo fixo de **28 dias**
* Mudanças sincronizadas globalmente
* Erros ou atrasos impactam diretamente **segurança de voo**

Neste projeto, cada ciclo AIRAC é tratado como um **snapshot versionado do estado operacional do mundo aeronáutico**.

---

## Arquitetura do Sistema

```
Fontes AIRAC (CSV / dados reais)
        ↓
Normalização de Dados
        ↓
Banco Histórico (AIRAC N, AIRAC N-1)
        ↓
Engine de Comparação
        ↓
Classificação de Mudanças
        ↓
Relatórios & Logs de Auditoria
```

---

## Estrutura do Projeto

```
airac-data-change-tracker/
│
├── data/
│   ├── raw/
│   │   ├── airac_2401/
│   │   └── airac_2402/
│   └── normalized/
│       ├── airac_2401/
│       └── airac_2402/
│
├── src/
│   ├── loader.py
│   ├── comparator.py
│   ├── classifier.py
│   └── run.py
│
├── reports/
│   └── airac_2402_vs_2401.csv
│
├── README.md
└── requirements.txt
```

---

## Stack Tecnológico

* **Python** – linguagem principal
* **Pandas** – manipulação e comparação de dados
* **CSV** – formato de dados (simula realidade operacional)
* **Logging** – rastreabilidade e auditoria
* **Git** – versionamento por ciclo AIRAC

> Importante: o foco do projeto é **engenharia de dados e raciocínio analítico**, não complexidade excessiva de código.

---

## Fluxo de Funcionamento

1. Importação dos dados AIRAC (ciclo atual e anterior)
2. Validação e normalização de campos críticos
3. Comparação linha a linha e campo a campo
4. Identificação do tipo de mudança
5. Classificação de impacto operacional (regra-based)
6. Geração de relatório auditável

---

## Tipos de Mudança Detectados

| Tipo     | Descrição              |
| -------- | ---------------------- |
| ADDED    | Nova entidade incluída |
| REMOVED  | Entidade removida      |
| MODIFIED | Campo alterado         |

---

## Classificação de Impacto

A classificação é **assistida**, nunca automática.

Exemplos de regras:

* Mudança de status operacional → impacto alto ou crítico
* Mudança de coordenadas → impacto em navegação
* Mudança de elevação → impacto potencial em performance

O sistema **sugere**, o humano **decide**.

---

## Exemplo de Saída

```
[MODIFIED]
Entidade: AIRPORT
ICAO: SBSP
Campo: status
Valor anterior: OPEN
Valor atual: CLOSED
Impacto sugerido: CRITICAL
```

---

## Métricas de Sucesso

* Redução do tempo de revisão manual
* Zero perda de mudanças relevantes
* Relatórios claros e reproduzíveis
* Facilidade de extensão para novas entidades

---

## Limitações Conhecidas

* Escopo atual limitado a aeródromos
* Não valida semanticamente com autoridade externa
* Classificação baseada em regras explícitas

Essas limitações são **intencionais** e refletem maturidade de engenharia.

---

## Evoluções Futuras

* Integração com NOTAM
* Interface web
* Visualização geográfica (GIS)
* Revisão colaborativa
* Integração com bancos oficiais

---

## Por que este projeto importa?

* AIRAC é crítico
* Mudanças são frequentes
* Erros são inaceitáveis
* Revisão manual pura não escala

Este sistema **multiplica a capacidade humana**, aumenta confiabilidade e reduz risco operacional.

---

## Autor

Projeto desenvolvido como estudo aplicado de **engenharia de dados aeronáuticos**, com foco em segurança operacional, rastreabilidade e apoio à decisão.
