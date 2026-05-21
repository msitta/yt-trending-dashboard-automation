# YouTube Trending: Data Validation & Tableau Dashboard   
## 🇧🇷 Resumo do Projeto   
Este projeto analisa tendências globais do YouTube para atender a uma solicitação dos gerentes de marketing Melanie e Ashok. O foco principal foi garantir a confiabilidade dos dados antes da visualização, superando conflitos de software e configurações regionais.

## O Desafio da Validação   
Durante a inspeção inicial, o arquivo CSV apresentou uma falha de visualização no Microsoft Excel (BR), comprimindo todos os dados em uma única coluna. Para garantir que não se tratava de uma corrupção estrutural (como quebras de linha indevidas), foi desenvolvido um script de validação em Python.

### Destaques Técnicos:   
* Validação com Regex: Uso de expressões regulares (\r?\n(?!\d)) para confirmar que cada linha do dataset correspondia a um novo registro iniciado por um ID numérico.   
   
* Análise de Localidade: Identificação do conflito entre o separador padrão (vírgula) e a configuração regional do Excel Brasil (ponto e vírgula).   
   
* Garantia de Integridade: Confirmação de que 100% dos 12.344 registros estavam íntegros antes da carga no Tableau.   
   
## 🇺🇸 Project Overview   
This project analyzes global YouTube trends to support marketing managers Melanie and Ashok. The primary focus was ensuring data reliability before visualization, overcoming software conflicts and regional settings.   
   
## The Validation Challenge   
During initial inspection, the CSV file failed to display correctly in Microsoft Excel (BR), compressing all data into a single column. To ensure this wasn't due to structural corruption (such as unexpected line breaks), a Python validation script was developed.   
   
### Technical Highlights:   
* Regex Validation: Used regular expressions (\r?\n(?!\d)) to confirm that each dataset line corresponded to a new record starting with a numeric ID.   
   
* Locale Analysis: Identified the conflict between the standard separator (comma) and the Brazilian Excel regional setting (semicolon).   
   
* Integrity Assurance: Confirmed that 100% of the 12,344 records were intact before Tableau ingestion.   
   
## 🛠 Tech Stack   
- Python: Data validation and structural integrity checks.   
- Regex: Pattern matching for record verification.   
- Tableau: Interactive dashboard and storytelling.   
- Git/GitHub: Version control and documentation.   