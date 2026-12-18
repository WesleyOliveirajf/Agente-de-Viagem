from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise SystemExit("GROQ_API_KEY não encontrada. Adicione GROQ_API_KEY=gsk_... no arquivo .env")



prompt_cidade = PromptTemplate(
    template= """
    Crie um roteiro de viagem
    para um casal na cidade {cidade},
    que adora praia, seja bem detalhista.
    """,
    input_variables=["cidade"],
)


modelo  = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7,
    api_key=api_key
)

cadeia = prompt_cidade | modelo | StrOutputParser()

resposta = cadeia.invoke(
    {
        "cidade" : "Vitoria"
    }
)
print(resposta)

