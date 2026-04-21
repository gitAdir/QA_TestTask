# AutoQA Specialist — Test Task Analysis

Este projeto consiste na análise técnica de um sistema de **AutoQA** que converte transcrições de aulas em sinais de qualidade pedagógica. O objetivo é validar a **confiabilidade** entre diferentes modelos de IA (GPT-4o e GPT-5.1) e a **utilidade preditiva** desses sinais em relação à retenção e presença dos alunos.

**Candidato:** Adir Venâncio de Brito Júnior  
**Data:** 21 de Abril de 2026

---

## 🛠️ Configuração do Ambiente

Siga os passos abaixo para preparar o seu ambiente local. O projeto utiliza bibliotecas padrão de ciência de dados para garantir estabilidade e precisão estatística.

### 1. Criar um Ambiente Virtual (venv)
O uso de um ambiente virtual isola as dependências deste projeto das demais bibliotecas do seu sistema.

**No Windows:**
bash
python -m venv venv
.\venv\Scripts\activate
No macOS/Linux:
python3 -m venv venv
source venv/bin/activate
2. Instalar Dependências
Com o ambiente ativado, instale as bibliotecas necessárias utilizando o arquivo requirements.txt. As versões foram especificadas para garantir total compatibilidade com o Python 3.12+.
pip install -r requirements.txt
(Caso ainda não tenha criado o arquivo, o conteúdo do requirements.txt deve ser:)
pandas>=2.1.0
numpy>=1.26.0
scikit-learn>=1.3.0

--------------------------------------------------------------------------------
## 📂 Arquivos de Dados
Para a execução correta do script, certifique-se de que os seguintes arquivos CSV (fornecidos para o teste) estejam na mesma pasta do código:
autoqa_output_gpt4o_240.csv: Saídas da IA — Modelo A.
autoqa_output_gpt51_240.csv: Saídas da IA — Modelo B.
outcomes_240.csv: Resultados reais dos alunos (presença e retenção).

--------------------------------------------------------------------------------
## 🚀 Como Executar a Análise
Com o ambiente configurado e os dados na pasta, execute o script principal via terminal:
python autoqa_analysis_notebook.py
Formatos Alternativos
O código também pode ser executado em ambientes interativos:
VS Code: Abra o arquivo .py e utilize as funcionalidades de células interativas (o script já contém marcadores # %%).
Jupyter: Se preferir, você pode renomear o arquivo para .ipynb para uma visualização em blocos de notas.

--------------------------------------------------------------------------------
## 📊 Estrutura da Análise
O script processa os dados em dois grandes blocos estratégicos:
BLOCK 1 — Reliability (Confiabilidade): Calcula a concordância bruta e o Cohen's Kappa entre os modelos. Aqui identificamos o "Inflation Gap", onde modelos mais novos tendem a ser mais "generosos" na pontuação.
BLOCK 2 — Predictive Usefulness (Utilidade Preditiva): Cruza as notas da IA com os desfechos reais dos alunos. Calculamos a correlação e o Lift (Impacto) de cada item na retenção (m1_retained) e na presença da aula seguinte (next_lesson_attended).
Toda a saída técnica (tabelas formatadas e interpretações dos itens) é impressa diretamente no console (stdout).

### Próximos Passos:
1.  Garanta que o arquivo `requirements.txt` contenha as versões que especifiquei.
2.  Certifique-se de que o nome do script é exatamente `autoqa_analysis_notebook.py`.
3.  Salve este **README.md** e o projeto estará pronto para entrega conforme os requisitos da Task 5 e do Memo [1-3].
