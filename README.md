# 🛡️ SAVA - Sistema de Auditoria e Validação de Acessos

O **SAVA** é uma solução automatizada em Python desenvolvida para cruzamento de dados de RH, permissões de acessos (IAM) e logs de utilização em ambientes corporativos.

## 🎯 Objetivo
Substituir a conferência manual de privilégios de usuários por um fluxo automatizado que identifica:
- Ex-funcionários com privilégios ativos ou acessos recentes.
- Contas ativas sem uso prolongado (> 30 dias).
- Inconsistências de perfil em conformidade com políticas de Segurança da Informação.

## 🛠️ Tecnologias Utilizadas
- **Python 3.10+**
- **Pandas**: Manipulação e cruzamento de dados.
- **SQLite3**: Armazenamento e execução de queries SQL.
- **Openpyxl**: Exportação de relatórios estruturados em Excel.

## 🚀 Como Executar
1. Instale as dependências:
   ```bash
   pip install pandas openpyxl