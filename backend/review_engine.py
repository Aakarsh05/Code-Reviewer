# backend/review_engine.py
from langchain import PromptTemplate, LLMChain
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline
from ast_parser import parse_code

# Load HF model
generator = pipeline("text-generation", model="bigcode/starcoder2-7b", device=-1)
llm = HuggingFacePipeline(pipeline=generator)

# Templates
bug_template = PromptTemplate(
    input_variables=["code", "ast"],
    template="""
Review the following code for possible bugs.
Code:
{code}
AST Summary:
{ast}

List potential issues clearly with line references if possible.
""",
)

security_template = PromptTemplate(
    input_variables=["code", "ast"],
    template="""
Check the following code for security flaws (SQL injection, unsafe eval, weak crypto).
Code:
{code}
AST Summary:
{ast}

Return issues in bullet points.
""",
)

def review_code(code: str, language="python"):
    ast = parse_code(code, language)
    ast_str = str(ast)

    bug_chain = LLMChain(llm=llm, prompt=bug_template)
    sec_chain = LLMChain(llm=llm, prompt=security_template)

    bug_review = bug_chain.run(code=code, ast=ast_str)
    sec_review = sec_chain.run(code=code, ast=ast_str)

    return {"bugs": bug_review, "security": sec_review}
