from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from pydantic import Field, BaseModel
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise SystemExit("GROQ_API_KEY não encontrada. Adicione GROQ_API_KEY=gsk_... no arquivo .env")


class Destino(BaseModel):
    cidade: str = Field(description="Lugar para visitar")
    motivo: str = Field(description="Motivo porque visitar esses lugares")


parseador = JsonOutputParser(pydantic_object=Destino)

prompt_cidade = PromptTemplate(
    template="""
    Crie um roteiro de viagem
    para um casal na cidade {cidade},
    que adora praia, seja bem detalhista.
    {formato_de_saida}
    """,
    input_variables=["cidade"],
    partial_variables={"formato_de_saida": parseador.get_format_instructions()},
)

modelo = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    api_key=api_key,
)

cadeia = prompt_cidade | modelo | parseador

resposta = cadeia.invoke({"cidade": "Vitoria"})
print(resposta)
