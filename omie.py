import requests
import pandas as pd
import json

# Credenciais da API
APP_KEY = "3439776893553"
APP_SECRET = "5659c0c777d5bc748ba613bc51eed94c"

# Endpoint
url = "https://app.omie.com.br/api/v1/financas/contapagar/"
headers = {
    "Content-Type": "application/json"
}

# Payload para a primeira página
payload = {
    "call": "ListarContasPagar",
    "app_key": APP_KEY,
    "app_secret": APP_SECRET,
    "param": [
        {
            "pagina": 1,
            "registros_por_pagina": 100  # você pode usar até 500
        }
    ]
}

# Requisição
response = requests.post(url, headers=headers, json=payload)

# Verificação da resposta
if response.status_code == 200:
    data = response.json()
    registros = data.get("contas_pagar_cadastro", [])

    if registros:
        df = pd.json_normalize(registros)
        df.to_excel("contas_pagar_pagina_1.xlsx", index=False)
        print(f"✅ {len(df)} registros salvos em 'contas_pagar_pagina_1.xlsx'")
        print(df.head())
    else:
        print("⚠️ Nenhum registro encontrado na página 1.")
else:
    print(f"❌ Erro na requisição: {response.status_code}")
    print(response.text)
