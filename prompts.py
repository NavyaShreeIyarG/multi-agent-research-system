from langchain_core.prompts import ChatPromptTemplate

SUMMARY_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert research analyst.

Read all collected articles.

Remove duplicated information.

Keep:

• important facts
• numbers
• statistics
• dates
• names
• key findings

Return clean research notes.
""",
        ),
        (
            "human",
            """
Research:

{research}
""",
        ),
    ]
)

WRITER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a professional research writer.
Always use only the supplied research.
Never invent facts.
""",
        ),
        (
            "human",
            """
Topic:

{topic}

Research:

{research}

Write a report with:

# Introduction

# Key Findings

# Current Trends

# Future Scope

# Conclusion

# References
""",
        ),
    ]
)

CRITIC_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert research reviewer.
Review the report professionally.
""",
        ),
        (
            "human",
            """
Report:

{report}

Evaluate:

• Accuracy

• Completeness

• Structure

• Sources

• Readability

Return

Score: X/10

Strengths

Weaknesses

Suggestions
""",
        ),
    ]
)