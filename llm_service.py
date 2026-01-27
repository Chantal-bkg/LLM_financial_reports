from openai import OpenAI

client = OpenAI(api_key="AIzaSyBVV6uIMgpnjuJovl2HDEHN-AKj8KaOkd8")

def generate_report(summary, institution, year):
    prompt = f"""
Tu es un analyste financier senior spécialisé dans les institutions universitaires.

Données financières vérifiées :
- Institution : {institution}
- Année : {year}
- Total revenus : {summary['total_revenue']}
- Total dépenses : {summary['total_expense']}
- Résultat net : {summary['net_result']}
- Principales sources de revenus : {summary['top_revenue_sources']}

Génère un rapport structuré avec :
1. Résumé exécutif
2. Analyse des revenus
3. Analyse des dépenses
4. Résultat financier
5. Points clés
6. Recommandations

Contraintes :
- N'invente aucun chiffre
- Ton professionnel
"""

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
