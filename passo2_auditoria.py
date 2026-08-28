import sqlite3
import pandas as pd
from datetime import datetime

def executar_auditoria():
    # 1. Conexão com o banco de dados
    conn = sqlite3.connect("sava.db")

    # 2. Carregar dados das 3 fontes usando SQL
    df_rh = pd.read_sql_query("SELECT * FROM funcionarios", conn)
    df_iam = pd.read_sql_query("SELECT * FROM permissoes", conn)
    df_logs = pd.read_sql_query("SELECT * FROM logs_acesso", conn)
    conn.close()

    # Tratamento de datas nos logs
    df_logs['data_acesso'] = pd.to_datetime(df_logs['data_acesso'])
    
    # Agrupa logs para obter a data do último acesso de cada usuário
    df_ultimo_acesso = df_logs.groupby('id_usuario')['data_acesso'].max().reset_index()

    # 3. Cruzamento dos Datasets (Merge/Join)
    df_auditoria = pd.merge(df_rh, df_iam[['id_usuario', 'perfil_acesso']], on='id_usuario', how='left')
    df_auditoria = pd.merge(df_auditoria, df_ultimo_acesso, on='id_usuario', how='left')

    # 4. Aplicação das Regras de Negócio e Governança de TI
    diagnosticos = []
    niveis_severidade = []
    hoje = datetime.now()

    for _, row in df_auditoria.iterrows():
        status_rh = row['status_rh']
        perfil = row['perfil_acesso']
        ultimo_acesso = row['data_acesso']

        # Regra A: Conta desligada com permissão ativa
        if status_rh == 'DESLIGADO' and pd.notnull(perfil):
            if pd.notnull(ultimo_acesso):
                diagnosticos.append("CRÍTICO: Ex-funcionário com acesso recente efetuado!")
                niveis_severidade.append("ALTO ALERTA")
            else:
                diagnosticos.append("ALTO: Ex-funcionário com privilégios ativos no sistema")
                niveis_severidade.append("ALTO")

        # Regra B: Conta ativa sem acesso há mais de 30 dias
        elif status_rh == 'ATIVO' and pd.notnull(ultimo_acesso):
            dias_inativo = (hoje - ultimo_acesso).days
            if dias_inativo > 30:
                diagnosticos.append(f"MÉDIO: Usuário inativo no sistema há {dias_inativo} dias")
                niveis_severidade.append("MÉDIO")
            else:
                diagnosticos.append("CONFORME: Acesso regular")
                niveis_severidade.append("OK")

        # Regra C: Conta ativa sem nenhum registro de login
        elif status_rh == 'ATIVO' and pd.isnull(ultimo_acesso):
            diagnosticos.append("BAIXO: Conta ativa sem histórico de login efetuado")
            niveis_severidade.append("BAIXO")

        else:
            diagnosticos.append("CONFORME")
            niveis_severidade.append("OK")

    # Inserindo os diagnósticos no DataFrame
    df_auditoria['diagnostico_seguranca'] = diagnosticos
    df_auditoria['severidade'] = niveis_severidade

    return df_auditoria

if __name__ == "__main__":
    df_resultado = executar_auditoria()
    print("--- 🚨 RESULTADO DA AUDITORIA SAVA 🚨 ---")
    print(df_resultado[['id_usuario', 'nome', 'status_rh', 'perfil_acesso', 'severidade', 'diagnostico_seguranca']])