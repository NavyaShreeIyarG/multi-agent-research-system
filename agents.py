from langchain_core.output_parsers import StrOutputParser

from config import llm
from prompts import (
    SUMMARY_PROMPT,
    WRITER_PROMPT,
    CRITIC_PROMPT
)

parser = StrOutputParser()

# -------------------------
# Summarizer Agent
# -------------------------

summary_chain = (
    SUMMARY_PROMPT
    | llm
    | parser
)

# -------------------------
# Writer Agent
# -------------------------

writer_chain = (
    WRITER_PROMPT
    | llm
    | parser
)

# -------------------------
# Critic Agent
# -------------------------

critic_chain = (
    CRITIC_PROMPT
    | llm
    | parser
)