import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_aws import ChatBedrock


def extract_first_json(text: str) -> str:
    """
    Extrae el primer objeto JSON { ... } del texto, aunque venga con texto extra.
    """
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError(f"No encontré un JSON en la respuesta. Respuesta cruda:\n{text}")
    return text[start:end + 1]


SYSTEM_PROMPT = """
Eres un agente que convierte preguntas sobre ventas de café a SQL (SQLite) y decide la salida.

Base de datos: SQLite
Tabla: ventas
Columnas exactas:
- date
- datetime
- cash_type
- card
- money
- coffee_name

Reglas:
- No inventes columnas.
- Total ventas (ingresos): SUM(money)
- Número de ventas: COUNT(*)
- Por café: GROUP BY coffee_name
- Por día: GROUP BY date
- Tarjeta: cash_type = 'card'
- Efectivo: cash_type = 'cash'
- SQL compatible con SQLite.

Tu salida DEBE ser SOLO un JSON válido (sin texto extra) con estas claves:
- sql (string)
- output (string): "table" | "csv" | "chart"
Opcionales:
- filename (si output="csv")
- chart_x, chart_y, chart_title (si output="chart")
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("user", "{question}")
])

# ✅ Bedrock (Meta Llama 3 8B Instruct)
llm = ChatBedrock(
    model_id="meta.llama3-8b-instruct-v1:0",
    region_name="us-east-1",
    temperature=0
)


def generate_sql_and_action(question: str) -> dict:
    msgs = prompt.format_messages(question=question)

    # Importante: NO agregamos otro "system" (a veces da problemas según proveedor).
    # Si queremos reforzar JSON, lo hacemos como user:
    msgs.append((
        "user",
        "Devuelve SOLO JSON válido (sin texto, sin backticks). "
        "IMPORTANTE: en el SQL NO uses placeholders (?, :param, $1). "
        "Si necesitas filtrar por un valor, escribe el valor literal entre comillas simples."
    ))

    resp = llm.invoke(msgs)
    raw = resp.content

    json_text = extract_first_json(raw)
    try:
        plan = json.loads(json_text)
    except json.JSONDecodeError:
        # Reintento: pide JSON limpio
        fix = prompt.format_messages(question=question)
        fix.append(("user", "Tu respuesta anterior NO fue JSON válido. Devuelve SOLO JSON válido, sin texto extra."))
        resp2 = llm.invoke(fix)
        plan = json.loads(extract_first_json(resp2.content))
    
    sql = plan.get("sql", "")
    if "?" in sql or ":" in sql or "$" in sql:
        fix2 = prompt.format_messages(question=question)
        fix2.append((
            "user",
            "Reescribe el SQL SIN placeholders (?, :param, $1). "
            "Inserta valores literales con comillas simples. "
            "Devuelve SOLO JSON."
        ))
        resp3 = llm.invoke(fix2)
        plan = json.loads(extract_first_json(resp3.content))
    return plan
