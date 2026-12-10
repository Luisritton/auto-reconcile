"""Screen texts of the dashboard, in English and Portuguese."""

TEXT = {
    "English": {
        "title": "Auto-Reconcile: bank reconciliation",
        "caption": "Matches bank transactions with invoices and lists what does not match. "
                   "The sample files are synthetic.",
        "how_title": "How it works",
        "how": (
            "**Rule 1: exact match.** The amount is equal, the date is inside the exact window "
            "(2 days by default) and the customer name is similar enough to the bank description. "
            "If more than one invoice qualifies, the closest date wins.\n\n"
            "**Rule 2: approximate match.** Only for transactions that rule 1 did not match. "
            "The amount is equal, the date is inside the approximate window (30 days by default) "
            "and the name is similar enough. The most similar name wins.\n\n"
            "The bank description alone never creates a match. Each invoice is used once.\n\n"
            "**Privacy.** This page runs on a hosting platform's servers. "
            "Upload only synthetic or anonymized data."
        ),
        "data": "Data",
        "source": "Data source",
        "sample": "Sample files",
        "upload": "Upload my files",
        "bank_file": "Bank statement (CSV)",
        "invoice_file": "Invoices (CSV)",
        "need_files": "Upload both CSV files in the sidebar to see the result.",
        "parameters": "Parameters",
        "exact_window": "Date window, exact match (days)",
        "similarity": "Minimum name similarity",
        "fuzzy_window": "Date window, approximate match (days)",
        "fuzzy_help": "Used only by the approximate rule, for late payments.",
        "error": "The files could not be processed: {error}",
        "rate": "Conciliation rate",
        "count": "Matched transactions",
        "pending_bank_amount": "Pending amount, bank",
        "pending_invoice_amount": "Pending amount, invoices",
        "chart_title": "How the transactions were matched",
        "type": "Type",
        "transactions": "Transactions",
        "exact": "Exact",
        "fuzzy": "Approximate",
        "unmatched": "Unmatched",
        "tabs": ["Matched", "Pending in the bank", "Pending invoices"],
        "download": "Download CSV",
    },
    "Português": {
        "title": "Auto-Reconcile: conciliação bancária",
        "caption": "Cruza o extrato bancário com as faturas e aponta o que não bate. "
                   "Os arquivos de exemplo são sintéticos.",
        "how_title": "Como funciona",
        "how": (
            "**Regra 1: correspondência exata.** O valor é igual, a data está dentro da janela exata "
            "(2 dias por padrão) e o nome do cliente é parecido o bastante com a descrição do banco. "
            "Se mais de uma fatura servir, vence a de data mais próxima.\n\n"
            "**Regra 2: correspondência aproximada.** Só para transações que não casaram na regra 1. "
            "O valor é igual, a data está dentro da janela aproximada (30 dias por padrão) "
            "e o nome é parecido o bastante. Vence o nome mais parecido.\n\n"
            "A descrição do banco sozinha nunca gera um casamento. Cada fatura é usada uma vez.\n\n"
            "**Privacidade.** Esta página roda nos servidores de uma plataforma de hospedagem. "
            "Envie somente dados sintéticos ou anonimizados."
        ),
        "data": "Dados",
        "source": "Fonte dos dados",
        "sample": "Arquivos de exemplo",
        "upload": "Enviar meus arquivos",
        "bank_file": "Extrato bancário (CSV)",
        "invoice_file": "Faturas (CSV)",
        "need_files": "Envie os dois arquivos CSV na barra lateral para ver o resultado.",
        "parameters": "Parâmetros",
        "exact_window": "Janela de datas, conciliação exata (dias)",
        "similarity": "Similaridade mínima do nome",
        "fuzzy_window": "Janela de datas, conciliação aproximada (dias)",
        "fuzzy_help": "Usada só na correspondência aproximada, para pagamentos atrasados.",
        "error": "Não foi possível processar os arquivos: {error}",
        "rate": "Taxa de conciliação",
        "count": "Transações conciliadas",
        "pending_bank_amount": "Valor pendente no banco",
        "pending_invoice_amount": "Valor de faturas pendentes",
        "chart_title": "Como as transações foram casadas",
        "type": "Tipo",
        "transactions": "Transações",
        "exact": "Exata",
        "fuzzy": "Aproximada",
        "unmatched": "Não conciliada",
        "tabs": ["Conciliadas", "Pendentes no banco", "Faturas pendentes"],
        "download": "Baixar CSV",
    },
}
