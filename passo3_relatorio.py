import pandas as pd
from passo2_auditoria import executar_auditoria

def gerar_relatorios():
    df_auditoria = executar_auditoria()

    # Formatar datas para exibição limpa no relatório
    if 'data_acesso' in df_auditoria.columns:
        df_auditoria['data_acesso'] = df_auditoria['data_acesso'].dt.strftime('%Y-%m-%d %H:%M:%S').fillna("Sem registro")

    # 1. Exportar para CSV
    df_auditoria.to_csv("relatorio_auditoria_sava.csv", index=False, encoding="utf-8-sig")
    print("📄 Arquivo 'relatorio_auditoria_sava.csv' gerado.")

    # 2. Exportar para Excel (.xlsx) com múltiplas abas
    with pd.ExcelWriter("relatorio_auditoria_sava.xlsx", engine="openpyxl") as writer:
        # Aba 1: Relatório Completo
        df_auditoria.to_excel(writer, sheet_name="Auditoria Completa", index=False)

        # Aba 2: Apenas Inconsistências (Onde severidade != OK)
        df_inconsistencias = df_auditoria[df_auditoria['severidade'] != 'OK']
        df_inconsistencias.to_excel(writer, sheet_name="Alertas de Segurança", index=False)

        # Aba 3: Resumo Executivo (Métricas agregadas)
        resumo = df_auditoria['severidade'].value_counts().reset_index()
        resumo.columns = ['Nível de Severidade', 'Total de Ocorrências']
        resumo.to_excel(writer, sheet_name="Resumo Executivo", index=False)

    print("📊 Arquivo Excel 'relatorio_auditoria_sava.xlsx' gerado com sucesso!")

if __name__ == "__main__":
    gerar_relatorios()